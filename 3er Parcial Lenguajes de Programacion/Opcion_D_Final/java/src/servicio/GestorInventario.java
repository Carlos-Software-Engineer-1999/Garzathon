package servicio;

import excepciones.*;
import modelos.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.stream.Collectors;

public class GestorInventario {
    private Map<String, Producto> productos;
    private List<Movimiento> movimientos;

    public GestorInventario() {
        this.productos = new HashMap<>();
        this.movimientos = new ArrayList<>();
    }

    public void registrarProducto(Producto p) throws ProductoDuplicadoException {
        if (productos.containsKey(p.getCodigo())) {
            throw new ProductoDuplicadoException("El código " + p.getCodigo() + " ya existe.");
        }
        productos.put(p.getCodigo(), p);
    }

    public void modificarProducto(String codigo, String nombre, String categoria, Double precio, Integer stockMin) 
            throws ProductoNoEncontradoException {
        Producto p = consultarProducto(codigo);
        if (nombre != null && !nombre.isEmpty()) p.setNombre(nombre);
        if (categoria != null && !categoria.isEmpty()) p.setCategoria(categoria);
        if (precio != null && precio > 0) p.setPrecioUnitario(precio);
        if (stockMin != null && stockMin >= 0) p.setStockMinimo(stockMin);
    }

    public Producto consultarProducto(String codigo) throws ProductoNoEncontradoException {
        Producto p = productos.get(codigo);
        if (p == null) {
            throw new ProductoNoEncontradoException("Producto " + codigo + " no encontrado.");
        }
        return p;
    }

    public List<Producto> buscarProductos(String termino) {
        String t = termino.toLowerCase();
        return productos.values().stream()
                .filter(p -> p.getNombre().toLowerCase().contains(t) || p.getCategoria().toLowerCase().contains(t))
                .collect(Collectors.toList());
    }

    public Movimiento registrarMovimiento(String codigo, TipoMovimiento tipo, int cantidad, String motivo) 
            throws ProductoNoEncontradoException, StockInsuficienteException, InventarioException {
        
        Producto p = consultarProducto(codigo);
        
        if (cantidad <= 0) {
            throw new InventarioException("La cantidad debe ser mayor a 0.");
        }

        if (tipo == TipoMovimiento.SALIDA && p.getExistencia() < cantidad) {
            throw new StockInsuficienteException(
                "Stock insuficiente para " + codigo + ". Disponible: " + p.getExistencia() + ", Solicitado: " + cantidad
            );
        }

        if (tipo == TipoMovimiento.ENTRADA) {
            p.setExistencia(p.getExistencia() + cantidad);
        } else {
            p.setExistencia(p.getExistencia() - cantidad);
        }

        Movimiento mov = new Movimiento(codigo, tipo, cantidad, motivo, p.getExistencia());
        movimientos.add(mov);
        return mov;
    }

    public List<String> procesarLoteConcurrente(List<Map<String, String>> lote) {
        List<String> resultados = Collections.synchronizedList(new ArrayList<>());
        ExecutorService executor = Executors.newFixedThreadPool(4);
        List<Future<?>> futures = new ArrayList<>();

        for (Map<String, String> item : lote) {
            futures.add(executor.submit(() -> {
                try {
                    String cod = item.get("codigo");
                    TipoMovimiento tip = TipoMovimiento.valueOf(item.get("tipo").toUpperCase());
                    int cant = Integer.parseInt(item.get("cantidad"));
                    String mot = item.get("motivo");
                    
                    registrarMovimiento(cod, tip, cant, mot);
                    resultados.add("[ÉXITO] Movimiento " + tip + " de " + cant + " unidades para " + cod);
                } catch (Exception e) {
                    resultados.add("[RECHAZADO] " + item.get("codigo") + ": " + e.getMessage());
                }
            }));
        }

        for (Future<?> f : futures) {
            try { f.get(); } catch (Exception e) { /* handled inside */ }
        }

        executor.shutdown();
        try {
            executor.awaitTermination(5, TimeUnit.SECONDS);
        } catch (InterruptedException e) {
            e.printStackTrace();
        }
        return resultados;
    }

    public List<Producto> obtenerAlertasBajoInventario() {
        return productos.values().stream()
                .filter(p -> p.getExistencia() <= p.getStockMinimo() || p.getExistencia() == 0)
                .collect(Collectors.toList());
    }

    public List<Movimiento> obtenerHistorial(String codigo, TipoMovimiento tipo) {
        return movimientos.stream()
                .filter(m -> codigo == null || m.getCodigoProducto().equals(codigo))
                .filter(m -> tipo == null || m.getTipo() == tipo)
                .collect(Collectors.toList());
    }

    public Map<String, Double> calcularValorInventario() {
        Map<String, Double> reporte = new LinkedHashMap<>();
        double total = productos.values().stream().mapToDouble(Producto::getValorTotal).sum();
        reporte.put("TOTAL", total);

        Map<String, Double> porCategoria = productos.values().stream()
                .collect(Collectors.groupingBy(Producto::getCategoria, Collectors.summingDouble(Producto::getValorTotal)));
        
        reporte.putAll(porCategoria);
        return reporte;
    }

    public List<Producto> ordenarProductos(String criterio, boolean desc) {
        Comparator<Producto> comp;
        switch (criterio.toLowerCase()) {
            case "precio":
                comp = Comparator.comparingDouble(Producto::getPrecioUnitario);
                break;
            case "existencia":
                comp = Comparator.comparingInt(Producto::getExistencia);
                break;
            case "categoria":
                comp = Comparator.comparing(Producto::getCategoria);
                break;
            default:
                comp = Comparator.comparing(Producto::getCodigo);
        }
        if (desc) comp = comp.reversed();
        
        return productos.values().stream().sorted(comp).collect(Collectors.toList());
    }

    public List<Producto> reporteDisponibles() {
        return productos.values().stream().filter(p -> p.getExistencia() > 0).collect(Collectors.toList());
    }

    public List<Producto> reporteAgotados() {
        return productos.values().stream().filter(p -> p.getExistencia() == 0).collect(Collectors.toList());
    }

    public List<Producto> reporteBajoInventario() {
        return productos.values().stream()
                .filter(p -> p.getExistencia() > 0 && p.getExistencia() <= p.getStockMinimo())
                .collect(Collectors.toList());
    }

    public List<Producto> reporteMayorValor(int topN) {
        return productos.values().stream()
                .sorted(Comparator.comparingDouble(Producto::getValorTotal).reversed())
                .limit(topN)
                .collect(Collectors.toList());
    }

    public Map<String, Producto> getProductos() { return productos; }
    public List<Movimiento> getMovimientos() { return movimientos; }
}
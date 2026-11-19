import excepciones.*;
import modelos.*;
import persistencia.Persistencia;
import servicio.GestorInventario;

import java.util.*;
import java.util.concurrent.TimeUnit;

public class Main {
    private static GestorInventario gestor = new GestorInventario();
    private static Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        cargarDatosIniciales();
        
        while (true) {
            System.out.println("\n=======================================================");
            System.out.println("   SISTEMA POLÍGLOTA DE CONTROL DE INVENTARIOS (JAVA)");
            System.out.println("=======================================================");
            System.out.println("1. Registrar nuevo producto");
            System.out.println("2. Modificar producto");
            System.out.println("3. Consultar producto por código");
            System.out.println("4. Buscar productos");
            System.out.println("5. Registrar ENTRADA");
            System.out.println("6. Registrar SALIDA");
            System.out.println("7. Alertas de bajo inventario");
            System.out.println("8. Historial de movimientos");
            System.out.println("9. Valor total del inventario");
            System.out.println("10. Ordenar productos");
            System.out.println("11. Generar reportes específicos");
            System.out.println("12. Procesar lote concurrente");
            System.out.println("13. Exportar datos (JSON/CSV)");
            System.out.println("14. Ejecutar Benchmark (Tiempos)");
            System.out.println("15. Salir");
            System.out.print("Seleccione una opción: ");
            
            String opcion = scanner.nextLine();
            try {
                switch (opcion) {
                    case "1": registrarProducto(); break;
                    case "2": modificarProducto(); break;
                    case "3": consultarProducto(); break;
                    case "4": buscarProductos(); break;
                    case "5": registrarMovimiento(TipoMovimiento.ENTRADA); break;
                    case "6": registrarMovimiento(TipoMovimiento.SALIDA); break;
                    case "7": alertasBajoInventario(); break;
                    case "8": historialMovimientos(); break;
                    case "9": valorInventario(); break;
                    case "10": ordenarProductos(); break;
                    case "11": reportesEspecificos(); break;
                    case "12": procesarLoteConcurrente(); break;
                    case "13": exportarDatos(); break;
                    case "14": ejecutarBenchmark(); break;
                    case "15":
                        System.out.println("Saliendo del sistema...");
                        System.exit(0);
                        break;
                    default:
                        System.out.println("Opción inválida.");
                }
            } catch (Exception e) {
                System.out.println("ERROR: " + e.getMessage());
            }
            System.out.println("\nPresione Enter para continuar...");
            scanner.nextLine();
        }
    }

    private static void cargarDatosIniciales() {
        try {
            List<Producto> prods = Persistencia.cargarProductosJson("../datos/inventario_pequeno.json");
            for (Producto p : prods) {
                try { gestor.registrarProducto(p); } catch (Exception ignored) {}
            }
            System.out.println("Datos iniciales cargados: " + prods.size() + " productos.");
        } catch (Exception e) {
            System.out.println("No se pudieron cargar los datos iniciales: " + e.getMessage());
        }
    }

    private static void registrarProducto() throws Exception {
        System.out.print("Código: "); String cod = scanner.nextLine();
        System.out.print("Nombre: "); String nom = scanner.nextLine();
        System.out.print("Categoría: "); String cat = scanner.nextLine();
        System.out.print("Precio (>0): "); double prec = Double.parseDouble(scanner.nextLine());
        System.out.print("Existencia (>=0): "); int exis = Integer.parseInt(scanner.nextLine());
        System.out.print("Stock Mínimo (>=0): "); int min = Integer.parseInt(scanner.nextLine());
        
        if (prec <= 0 || exis < 0 || min < 0) throw new InventarioException("Valores numéricos inválidos.");
        gestor.registrarProducto(new Producto(cod, nom, cat, prec, exis, min));
        System.out.println("Producto registrado.");
    }

    private static void modificarProducto() throws Exception {
        System.out.print("Código del producto: "); String cod = scanner.nextLine();
        Producto p = gestor.consultarProducto(cod);
        
        System.out.print("Nuevo nombre (" + p.getNombre() + "): "); String nom = scanner.nextLine();
        System.out.print("Nueva categoría (" + p.getCategoria() + "): "); String cat = scanner.nextLine();
        System.out.print("Nuevo precio (" + p.getPrecioUnitario() + "): "); String precStr = scanner.nextLine();
        System.out.print("Nuevo stock mínimo (" + p.getStockMinimo() + "): "); String minStr = scanner.nextLine();
        
        Double prec = precStr.isEmpty() ? null : Double.parseDouble(precStr);
        Integer min = minStr.isEmpty() ? null : Integer.parseInt(minStr);
        
        gestor.modificarProducto(cod, nom, cat, prec, min);
        System.out.println("Producto modificado.");
    }

    private static void consultarProducto() throws Exception {
        System.out.print("Código: "); String cod = scanner.nextLine();
        Producto p = gestor.consultarProducto(cod);
        System.out.println("\n--- Detalle ---");
        System.out.println("Código: " + p.getCodigo() + " | Nombre: " + p.getNombre());
        System.out.println("Categoría: " + p.getCategoria() + " | Precio: $" + p.getPrecioUnitario());
        System.out.println("Existencia: " + p.getExistencia() + " | Mínimo: " + p.getStockMinimo());
    }

    private static void buscarProductos() {
        System.out.print("Término de búsqueda: "); String term = scanner.nextLine();
        List<Producto> res = gestor.buscarProductos(term);
        if (res.isEmpty()) {
            System.out.println("No se encontraron resultados.");
        } else {
            for (Producto p : res) {
                System.out.println(p.getCodigo() + " | " + p.getNombre() + " | " + p.getCategoria() + " | Exist: " + p.getExistencia());
            }
        }
    }

    private static void registrarMovimiento(TipoMovimiento tipo) throws Exception {
        System.out.print("Código del producto: "); String cod = scanner.nextLine();
        System.out.print("Cantidad: "); int cant = Integer.parseInt(scanner.nextLine());
        System.out.print("Motivo: "); String mot = scanner.nextLine();
        
        Movimiento m = gestor.registrarMovimiento(cod, tipo, cant, mot);
        System.out.println("Movimiento registrado. Nueva existencia: " + m.getExistenciaResultante());
    }

    private static void alertasBajoInventario() {
        List<Producto> alertas = gestor.obtenerAlertasBajoInventario();
        System.out.println("\n--- ALERTAS ---");
        if (alertas.isEmpty()) {
            System.out.println("Todo el inventario está por encima del stock mínimo.");
        } else {
            for (Producto p : alertas) {
                String status = p.getExistencia() == 0 ? "AGOTADO" : "BAJO INVENTARIO";
                System.out.println("[" + status + "] " + p.getCodigo() + " - " + p.getNombre() + " (Exist: " + p.getExistencia() + ")");
            }
        }
    }

    private static void historialMovimientos() {
        System.out.print("Filtrar por código (Enter para todos): "); String cod = scanner.nextLine();
        System.out.print("Filtrar por tipo ENTRADA/SALIDA (Enter para todos): "); String tipoStr = scanner.nextLine();
        
        TipoMovimiento tipo = tipoStr.isEmpty() ? null : TipoMovimiento.valueOf(tipoStr.toUpperCase());
        List<Movimiento> movs = gestor.obtenerHistorial(cod.isEmpty() ? null : cod, tipo);
        
        System.out.println("\n--- HISTORIAL ---");
        for (Movimiento m : movs) {
            System.out.println(m.getFechaHoraString() + " | " + m.getTipo() + " | " + m.getCodigoProducto() + " | Cant: " + m.getCantidad());
        }
    }

    private static void valorInventario() {
        Map<String, Double> reporte = gestor.calcularValorInventario();
        System.out.println("\n--- VALORIZACIÓN ---");
        System.out.printf("Valor Total: $%.2f\n", reporte.get("TOTAL"));
        reporte.forEach((k, v) -> {
            if (!k.equals("TOTAL")) System.out.printf("  - %s: $%.2f\n", k, v);
        });
    }

    private static void ordenarProductos() {
        System.out.print("Ordenar por (precio/existencia/categoria): "); String crit = scanner.nextLine();
        System.out.print("¿Descendente? (S/N): "); boolean desc = scanner.nextLine().equalsIgnoreCase("S");
        
        List<Producto> lista = gestor.ordenarProductos(crit, desc);
        for (Producto p : lista) {
            System.out.println(p.getCodigo() + " | " + p.getNombre() + " | $" + p.getPrecioUnitario() + " | Exist: " + p.getExistencia());
        }
    }

    private static void reportesEspecificos() {
        System.out.println("\n1. Disponibles | 2. Agotados | 3. Bajo Inventario | 4. Mayor Valor");
        System.out.print("Seleccione reporte: "); String op = scanner.nextLine();
        
        List<Producto> res;
        switch (op) {
            case "1": res = gestor.reporteDisponibles(); break;
            case "2": res = gestor.reporteAgotados(); break;
            case "3": res = gestor.reporteBajoInventario(); break;
            case "4": res = gestor.reporteMayorValor(5); break;
            default: System.out.println("Inválido"); return;
        }
        
        System.out.println("\n--- RESULTADOS ---");
        for (Producto p : res) {
            System.out.println(p.getCodigo() + " | " + p.getNombre() + " | Exist: " + p.getExistencia());
        }
    }

    private static void procesarLoteConcurrente() {
        System.out.println("Procesando lote de prueba concurrente...");
        List<Map<String, String>> lote = new ArrayList<>();
        lote.add(Map.of("codigo", "PROD-001", "tipo", "ENTRADA", "cantidad", "10", "motivo", "Lote"));
        lote.add(Map.of("codigo", "PROD-002", "tipo", "SALIDA", "cantidad", "3", "motivo", "Lote"));
        lote.add(Map.of("codigo", "PROD-003", "tipo", "SALIDA", "cantidad", "999", "motivo", "Falla forzada"));
        
        List<String> res = gestor.procesarLoteConcurrente(lote);
        for (String r : res) {
            System.out.println(r);
        }
    }

    private static void exportarDatos() throws Exception {
        System.out.println("1. Exportar Productos JSON | 2. Exportar Productos CSV | 3. Exportar Movimientos JSON");
        System.out.print("Seleccione: "); String op = scanner.nextLine();
        
        if (op.equals("1")) {
            Persistencia.exportarProductosJson(gestor.getProductos().values(), "productos_export.json");
            System.out.println("Exportado.");
        } else if (op.equals("2")) {
            Persistencia.exportarProductosCsv(gestor.getProductos().values(), "productos_export.csv");
            System.out.println("Exportado.");
        } else if (op.equals("3")) {
            Persistencia.exportarMovimientosJson(gestor.getMovimientos(), "movimientos_export.json");
            System.out.println("Exportado.");
        }
    }

    private static void ejecutarBenchmark() {
        System.out.println("\n--- BENCHMARK ---");
        String[] archivos = {"inventario_pequeno.json", "inventario_mediano.json", "inventario_grande.json"};
        
        for (String archivo : archivos) {
            try {
                List<Producto> prods = Persistencia.cargarProductosJson("../datos/" + archivo);
                List<Map<String, String>> lote = Persistencia.cargarLoteMovimientosJson("../datos/" + archivo);
                
                GestorInventario g = new GestorInventario();
                for (Producto p : prods) g.registrarProducto(p);
                
                long inicio = System.nanoTime();
                g.procesarLoteConcurrente(lote);
                long fin = System.nanoTime();
                
                double ms = (fin - inicio) / 1_000_000.0;
                System.out.printf("[+] %s -> Productos: %d, Movimientos: %d, Tiempo: %.2f ms\n", 
                    archivo, prods.size(), lote.size(), ms);
            } catch (Exception e) {
                System.out.println("Error en benchmark " + archivo + ": " + e.getMessage());
            }
        }
    }
}
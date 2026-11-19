package persistencia;

import modelos.*;
import java.io.*;
import java.nio.file.*;
import java.util.*;

public class Persistencia {

    public static List<Producto> cargarProductosJson(String filepath) throws IOException {
        List<Producto> lista = new ArrayList<>();
        File file = new File(filepath);
        if (!file.exists()) return lista;

        String content = new String(Files.readAllBytes(Paths.get(filepath)));
        // Parser simplificado basado en la estructura de nuestros datos
        String[] blocks = content.split("\\{");
        for (String block : blocks) {
            if (block.contains("\"codigo\":")) {
                String codigo = extraerValor(block, "codigo");
                String nombre = extraerValor(block, "nombre");
                String categoria = extraerValor(block, "categoria");
                double precio = Double.parseDouble(extraerValor(block, "precio_unitario"));
                int existencia = Integer.parseInt(extraerValor(block, "existencia"));
                int stockMin = Integer.parseInt(extraerValor(block, "stock_minimo"));
                lista.add(new Producto(codigo, nombre, categoria, precio, existencia, stockMin));
            }
        }
        return lista;
    }

    public static List<Map<String, String>> cargarLoteMovimientosJson(String filepath) throws IOException {
        List<Map<String, String>> lote = new ArrayList<>();
        File file = new File(filepath);
        if (!file.exists()) return lote;

        String content = new String(Files.readAllBytes(Paths.get(filepath)));
        String[] blocks = content.split("\\{");
        boolean inLote = false;
        for (String block : blocks) {
            if (block.contains("\"movimientos_lote\"")) inLote = true;
            if (inLote && block.contains("\"codigo\":") && !block.contains("\"precio_unitario\"")) {
                Map<String, String> mov = new HashMap<>();
                mov.put("codigo", extraerValor(block, "codigo"));
                mov.put("tipo", extraerValor(block, "tipo"));
                mov.put("cantidad", extraerValor(block, "cantidad"));
                mov.put("motivo", extraerValor(block, "motivo"));
                lote.add(mov);
            }
        }
        return lote;
    }

    private static String extraerValor(String block, String key) {
        String patron = "\"" + key + "\":\\s*\"?([^\",\\n]+)\"?";
        java.util.regex.Pattern p = java.util.regex.Pattern.compile(patron);
        java.util.regex.Matcher m = p.matcher(block);
        if (m.find()) return m.group(1).trim();
        return "";
    }

    public static void exportarProductosJson(Collection<Producto> prods, String filepath) throws IOException {
        StringBuilder sb = new StringBuilder("[\n");
        int i = 0;
        for (Producto p : prods) {
            sb.append(p.toJson());
            if (++i < prods.size()) sb.append(",");
            sb.append("\n");
        }
        sb.append("]");
        Files.write(Paths.get(filepath), sb.toString().getBytes());
    }

    public static void exportarProductosCsv(Collection<Producto> prods, String filepath) throws IOException {
        StringBuilder sb = new StringBuilder("codigo,nombre,categoria,precio_unitario,existencia,stock_minimo\n");
        for (Producto p : prods) {
            sb.append(String.format("%s,%s,%s,%.2f,%d,%d\n", 
                p.getCodigo(), p.getNombre(), p.getCategoria(), p.getPrecioUnitario(), p.getExistencia(), p.getStockMinimo()));
        }
        Files.write(Paths.get(filepath), sb.toString().getBytes());
    }

    public static void exportarMovimientosJson(List<Movimiento> movs, String filepath) throws IOException {
        StringBuilder sb = new StringBuilder("[\n");
        for (int i = 0; i < movs.size(); i++) {
            sb.append(movs.get(i).toJson());
            if (i < movs.size() - 1) sb.append(",");
            sb.append("\n");
        }
        sb.append("]");
        Files.write(Paths.get(filepath), sb.toString().getBytes());
    }
}
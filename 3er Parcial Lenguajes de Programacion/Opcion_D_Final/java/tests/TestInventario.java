import modelos.*;
import servicio.GestorInventario;
import excepciones.*;

public class TestInventario {
    public static void main(String[] args) {
        System.out.println("Iniciando pruebas unitarias Java...");
        int pasadas = 0;

        try {
            // Test 1: Registro exitoso
            GestorInventario g = new GestorInventario();
            g.registrarProducto(new Producto("P001", "Test", "Cat", 100.0, 10, 2));
            if (g.getProductos().size() == 1) { System.out.println("Test 1: OK"); pasadas++; }
            
            // Test 2: Registro duplicado
            try {
                g.registrarProducto(new Producto("P001", "Test2", "Cat", 100.0, 10, 2));
                System.out.println("Test 2: FALLÓ (No lanzó excepción)");
            } catch (ProductoDuplicadoException e) {
                System.out.println("Test 2: OK");
                pasadas++;
            }

            // Test 3: Entrada exitosa
            g.registrarMovimiento("P001", TipoMovimiento.ENTRADA, 5, "Test");
            if (g.consultarProducto("P001").getExistencia() == 15) { System.out.println("Test 3: OK"); pasadas++; }

            // Test 4: Salida con stock insuficiente
            try {
                g.registrarMovimiento("P001", TipoMovimiento.SALIDA, 20, "Test");
                System.out.println("Test 4: FALLÓ (No lanzó excepción)");
            } catch (StockInsuficienteException e) {
                System.out.println("Test 4: OK");
                pasadas++;
            }

            // Test 5: Alerta bajo inventario
            g.registrarMovimiento("P001", TipoMovimiento.SALIDA, 14, "Test");
            if (g.obtenerAlertasBajoInventario().size() == 1) { System.out.println("Test 5: OK"); pasadas++; }

            System.out.println("\nResultados: " + pasadas + "/5 pruebas pasadas.");
            if (pasadas == 5) System.exit(0);
            else System.exit(1);

        } catch (Exception e) {
            System.err.println("ERROR FATAL EN PRUEBAS: " + e.getMessage());
            System.exit(1);
        }
    }
}
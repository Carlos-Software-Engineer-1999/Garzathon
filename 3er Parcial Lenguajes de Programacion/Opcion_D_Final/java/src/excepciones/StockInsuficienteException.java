package excepciones;

public class StockInsuficienteException extends InventarioException {
    public StockInsuficienteException(String mensaje) {
        super(mensaje);
    }
}
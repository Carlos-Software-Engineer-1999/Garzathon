package excepciones;

public class ProductoNoEncontradoException extends InventarioException {
    public ProductoNoEncontradoException(String mensaje) {
        super(mensaje);
    }
}
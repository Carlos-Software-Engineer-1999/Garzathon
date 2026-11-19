package excepciones;

public class ProductoDuplicadoException extends InventarioException {
    public ProductoDuplicadoException(String mensaje) {
        super(mensaje);
    }
}
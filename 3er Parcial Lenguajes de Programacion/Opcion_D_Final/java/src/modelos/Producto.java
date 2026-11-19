package modelos;

public class Producto {
    private String codigo;
    private String nombre;
    private String categoria;
    private double precioUnitario;
    private int existencia;
    private int stockMinimo;

    public Producto(String codigo, String nombre, String categoria, double precioUnitario, int existencia, int stockMinimo) {
        this.codigo = codigo;
        this.nombre = nombre;
        this.categoria = categoria;
        this.precioUnitario = precioUnitario;
        this.existencia = existencia;
        this.stockMinimo = stockMinimo;
    }

    public String getCodigo() { return codigo; }
    public String getNombre() { return nombre; }
    public void setNombre(String nombre) { this.nombre = nombre; }
    public String getCategoria() { return categoria; }
    public void setCategoria(String categoria) { this.categoria = categoria; }
    public double getPrecioUnitario() { return precioUnitario; }
    public void setPrecioUnitario(double precioUnitario) { this.precioUnitario = precioUnitario; }
    public int getExistencia() { return existencia; }
    public void setExistencia(int existencia) { this.existencia = existencia; }
    public int getStockMinimo() { return stockMinimo; }
    public void setStockMinimo(int stockMinimo) { this.stockMinimo = stockMinimo; }

    public double getValorTotal() {
        return precioUnitario * existencia;
    }

    public String toJson() {
        return String.format(
            "{\n" +
            "      \"codigo\": \"%s\",\n" +
            "      \"nombre\": \"%s\",\n" +
            "      \"categoria\": \"%s\",\n" +
            "      \"precio_unitario\": %.2f,\n" +
            "      \"existencia\": %d,\n" +
            "      \"stock_minimo\": %d\n" +
            "    }",
            codigo, nombre, categoria, precioUnitario, existencia, stockMinimo
        );
    }
}
package modelos;

import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.UUID;

public class Movimiento {
    private String idMovimiento;
    private LocalDateTime fechaHora;
    private String codigoProducto;
    private TipoMovimiento tipo;
    private int cantidad;
    private String motivo;
    private int existenciaResultante;

    public Movimiento(String codigoProducto, TipoMovimiento tipo, int cantidad, String motivo, int existenciaResultante) {
        this.idMovimiento = UUID.randomUUID().toString();
        this.fechaHora = LocalDateTime.now();
        this.codigoProducto = codigoProducto;
        this.tipo = tipo;
        this.cantidad = cantidad;
        this.motivo = motivo;
        this.existenciaResultante = existenciaResultante;
    }

    public String getIdMovimiento() { return idMovimiento; }
    public String getCodigoProducto() { return codigoProducto; }
    public TipoMovimiento getTipo() { return tipo; }
    public int getCantidad() { return cantidad; }
    public String getMotivo() { return motivo; }
    public int getExistenciaResultante() { return existenciaResultante; }
    public String getFechaHoraString() {
        return fechaHora.format(DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss"));
    }

    public String toJson() {
        return String.format(
            "{\n" +
            "      \"id_movimiento\": \"%s\",\n" +
            "      \"fecha_hora\": \"%s\",\n" +
            "      \"codigo_producto\": \"%s\",\n" +
            "      \"tipo\": \"%s\",\n" +
            "      \"cantidad\": %d,\n" +
            "      \"motivo\": \"%s\",\n" +
            "      \"existencia_resultante\": %d\n" +
            "    }",
            idMovimiento, getFechaHoraString(), codigoProducto, tipo.name(), cantidad, motivo, existenciaResultante
        );
    }
}
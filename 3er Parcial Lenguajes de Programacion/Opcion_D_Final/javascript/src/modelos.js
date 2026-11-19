export class InventarioError extends Error {
    constructor(mensaje) {
        super(mensaje);
        this.name = "InventarioError";
    }
}

export class ProductoNoEncontradoError extends InventarioError {
    constructor(mensaje) {
        super(mensaje);
        this.name = "ProductoNoEncontradoError";
    }
}

export class ProductoDuplicadoError extends InventarioError {
    constructor(mensaje) {
        super(mensaje);
        this.name = "ProductoDuplicadoError";
    }
}

export class StockInsuficienteError extends InventarioError {
    constructor(mensaje) {
        super(mensaje);
        this.name = "StockInsuficienteError";
    }
}

export class Producto {
    constructor(codigo, nombre, categoria, precio_unitario, existencia, stock_minimo) {
        this.codigo = codigo;
        this.nombre = nombre;
        this.categoria = categoria;
        this.precio_unitario = Number(precio_unitario);
        this.existencia = Number(existencia);
        this.stock_minimo = Number(stock_minimo);
    }

    get valorTotal() {
        return this.precio_unitario * this.existencia;
    }
}

export class Movimiento {
    constructor(codigo_producto, tipo, cantidad, motivo, existencia_resultante) {
        this.id_movimiento = crypto.randomUUID();
        this.fecha_hora = new Date().toISOString();
        this.codigo_producto = codigo_producto;
        this.tipo = tipo;
        this.cantidad = Number(cantidad);
        this.motivo = motivo;
        this.existencia_resultante = Number(existencia_resultante);
    }
}
import { EventEmitter } from 'events';
import { 
    Producto, Movimiento, 
    ProductoDuplicadoError, ProductoNoEncontradoError, 
    StockInsuficienteError, InventarioError 
} from './modelos.js';

export class GestorInventario extends EventEmitter {
    constructor() {
        super();
        this.productos = new Map();
        this.movimientos = [];
    }

    registrarProducto(producto) {
        if (this.productos.has(producto.codigo)) {
            throw new ProductoDuplicadoError(`El código ${producto.codigo} ya está registrado.`);
        }
        this.productos.set(producto.codigo, producto);
    }

    modificarProducto(codigo, { nombre, categoria, precio_unitario, stock_minimo }) {
        const producto = this.consultarProducto(codigo);
        if (nombre) producto.nombre = nombre;
        if (categoria) producto.categoria = categoria;
        if (precio_unitario !== undefined && precio_unitario > 0) producto.precio_unitario = Number(precio_unitario);
        if (stock_minimo !== undefined && stock_minimo >= 0) producto.stock_minimo = Number(stock_minimo);
        return producto;
    }

    consultarProducto(codigo) {
        if (!this.productos.has(codigo)) {
            throw new ProductoNoEncontradoError(`Producto ${codigo} no encontrado.`);
        }
        return this.productos.get(codigo);
    }

    buscarProductos(termino) {
        const t = termino.toLowerCase();
        return Array.from(this.productos.values()).filter(
            p => p.nombre.toLowerCase().includes(t) || p.categoria.toLowerCase().includes(t)
        );
    }

    registrarMovimiento(codigo, tipo, cantidad, motivo) {
        const producto = this.consultarProducto(codigo);
        const cant = Number(cantidad);

        if (cant <= 0) {
            throw new InventarioError("La cantidad debe ser mayor a 0.");
        }

        if (tipo === "SALIDA" && producto.existencia < cant) {
            throw new StockInsuficienteError(
                `Stock insuficiente para ${codigo}. Disponible: ${producto.existencia}, Solicitado: ${cant}`
            );
        }

        if (tipo === "ENTRADA") {
            producto.existencia += cant;
        } else if (tipo === "SALIDA") {
            producto.existencia -= cant;
        } else {
            throw new InventarioError("Tipo de movimiento inválido (use ENTRADA o SALIDA).");
        }

        const mov = new Movimiento(codigo, tipo, cant, motivo, producto.existencia);
        this.movimientos.push(mov);

        // Emitir alerta en tiempo real si el stock cae a nivel crítico
        if (producto.existencia <= producto.stock_minimo || producto.existencia === 0) {
            this.emit('bajoInventario', producto);
        }

        return mov;
    }

    async procesarLote(lote) {
        const resultados = [];
        for (const item of lote) {
            try {
                // Simulamos un pequeño delay asíncrono para procesamiento en lote
                await new Promise(resolve => setTimeout(resolve, 10));
                const mov = this.registrarMovimiento(item.codigo, item.tipo, item.cantidad, item.motivo);
                resultados.push({ status: "OK", detalle: mov });
            } catch (error) {
                resultados.push({ status: "ERROR", detalle: error.message, movimiento: item });
            }
        }
        return resultados;
    }

    obtenerHistorial(codigoFiltro = null, tipoFiltro = null) {
        return this.movimientos.filter(m => {
            const matchCodigo = codigoFiltro ? m.codigo_producto === codigoFiltro : true;
            const matchTipo = tipoFiltro ? m.tipo === tipoFiltro : true;
            return matchCodigo && matchTipo;
        });
    }

    calcularValorInventario() {
        const productosArr = Array.from(this.productos.values());
        
        const valorTotal = productosArr.reduce((acc, p) => acc + p.valorTotal, 0);
        
        const desglosePorCategoria = productosArr.reduce((acc, p) => {
            acc[p.categoria] = (acc[p.categoria] || 0) + p.valorTotal;
            return acc;
        }, {});

        return { total: valorTotal, categorias: desglosePorCategoria };
    }

    ordenarProductos(criterio, descendente = false) {
        let productosArr = Array.from(this.productos.values());
        
        productosArr.sort((a, b) => {
            let comparacion = 0;
            if (criterio === "precio") comparacion = a.precio_unitario - b.precio_unitario;
            else if (criterio === "existencia") comparacion = a.existencia - b.existencia;
            else if (criterio === "categoria") comparacion = a.categoria.localeCompare(b.categoria);
            else comparacion = a.codigo.localeCompare(b.codigo);
            
            return descendente ? -comparacion : comparacion;
        });

        return productosArr;
    }

    reporteDisponibles() {
        return Array.from(this.productos.values()).filter(p => p.existencia > 0);
    }

    reporteAgotados() {
        return Array.from(this.productos.values()).filter(p => p.existencia === 0);
    }

    reporteBajoInventario() {
        return Array.from(this.productos.values()).filter(p => p.existencia > 0 && p.existencia <= p.stock_minimo);
    }

    reporteMayorValor(topN = 5) {
        return Array.from(this.productos.values())
            .sort((a, b) => b.valorTotal - a.valorTotal)
            .slice(0, topN);
    }
}
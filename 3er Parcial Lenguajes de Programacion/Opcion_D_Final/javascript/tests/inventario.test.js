import test from 'node:test';
import assert from 'node:assert';
import { GestorInventario } from '../src/gestor.js';
import { Producto, StockInsuficienteError, ProductoDuplicadoError } from '../src/modelos.js';

test('Registro de producto exitoso', () => {
    const gestor = new GestorInventario();
    gestor.registrarProducto(new Producto("P001", "Laptop", "Electrónica", 1000, 10, 2));
    assert.strictEqual(gestor.productos.size, 1);
});

test('Evitar registro de producto duplicado', () => {
    const gestor = new GestorInventario();
    gestor.registrarProducto(new Producto("P001", "Laptop", "Electrónica", 1000, 10, 2));
    assert.throws(() => {
        gestor.registrarProducto(new Producto("P001", "Laptop 2", "Electrónica", 1200, 5, 2));
    }, ProductoDuplicadoError);
});

test('Movimiento de ENTRADA actualiza el stock', () => {
    const gestor = new GestorInventario();
    gestor.registrarProducto(new Producto("P001", "Laptop", "Electrónica", 1000, 10, 2));
    gestor.registrarMovimiento("P001", "ENTRADA", 5, "Prueba");
    assert.strictEqual(gestor.consultarProducto("P001").existencia, 15);
});

test('Movimiento de SALIDA falla por stock insuficiente', () => {
    const gestor = new GestorInventario();
    gestor.registrarProducto(new Producto("P001", "Laptop", "Electrónica", 1000, 10, 2));
    assert.throws(() => {
        gestor.registrarMovimiento("P001", "SALIDA", 15, "Prueba");
    }, StockInsuficienteError);
});

test('Emisión de evento al llegar a bajo inventario', () => {
    const gestor = new GestorInventario();
    gestor.registrarProducto(new Producto("P001", "Laptop", "Electrónica", 1000, 10, 3));
    
    // Escuchador del evento
    let eventoDisparado = false;
    gestor.on('bajoInventario', (producto) => {
        eventoDisparado = true;
        assert.strictEqual(producto.codigo, "P001");
        assert.strictEqual(producto.existencia, 3);
    });

    // Ejecutar movimiento que deja el stock en el límite mínimo
    gestor.registrarMovimiento("P001", "SALIDA", 7, "Prueba de evento");
    
    assert.strictEqual(eventoDisparado, true);
});
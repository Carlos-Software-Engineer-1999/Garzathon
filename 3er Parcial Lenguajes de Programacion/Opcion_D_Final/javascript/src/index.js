import readline from 'readline';
import { GestorInventario } from './gestor.js';
import { Producto } from './modelos.js';
import * as DB from './persistencia.js';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const DATOS_DIR = path.join(__dirname, '..', '..', 'datos');

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

const preguntar = (texto) => new Promise(resolve => rl.question(texto, resolve));

const gestor = new GestorInventario();

// EVENT LISTENER: Alerta de bajo inventario en tiempo real
gestor.on('bajoInventario', (producto) => {
    console.log(`\n\x1b[31m[ALERTA AUTOMÁTICA]\x1b[0m El producto ${producto.codigo} (${producto.nombre}) ha llegado al nivel crítico. Existencia actual: ${producto.existencia} (Mínimo: ${producto.stock_minimo})`);
});

const pausar = async () => {
    await preguntar("\nPresione Enter para continuar...");
};

const cargarDatosIniciales = async () => {
    const filepath = path.join(DATOS_DIR, 'inventario_pequeno.json');
    const productosRaw = await DB.cargarProductosJSON(filepath);
    
    productosRaw.forEach(p => {
        try {
            gestor.registrarProducto(new Producto(p.codigo, p.nombre, p.categoria, p.precio_unitario, p.existencia, p.stock_minimo));
        } catch (e) { /* Ignorar duplicados */ }
    });
    console.log(`Datos iniciales cargados: ${gestor.productos.size} productos.`);
};

const menu = async () => {
    await cargarDatosIniciales();

    while (true) {
        console.log("\n=======================================================");
        console.log("   SISTEMA POLÍGLOTA DE CONTROL DE INVENTARIOS (NODE.JS)");
        console.log("=======================================================");
        console.log("1. Registrar nuevo producto");
        console.log("2. Modificar producto");
        console.log("3. Consultar producto por código");
        console.log("4. Buscar productos");
        console.log("5. Registrar ENTRADA");
        console.log("6. Registrar SALIDA");
        console.log("7. Generar alertas bajo inventario (Manual)");
        console.log("8. Historial de movimientos");
        console.log("9. Valor total del inventario");
        console.log("10. Ordenar productos");
        console.log("11. Generar reportes específicos");
        console.log("12. Procesar lote asíncrono");
        console.log("13. Exportar datos (JSON/CSV)");
        console.log("14. Ejecutar Benchmark (Tiempos)");
        console.log("15. Salir");
        console.log("=======================================================");

        const opcion = await preguntar("Seleccione una opción: ");

        try {
            switch (opcion) {
                case "1": {
                    const codigo = await preguntar("Código (ej. PROD-001): ");
                    const nombre = await preguntar("Nombre: ");
                    const categoria = await preguntar("Categoría: ");
                    const precio = parseFloat(await preguntar("Precio (> 0): "));
                    const existencia = parseInt(await preguntar("Existencia inicial (>= 0): "));
                    const stock_minimo = parseInt(await preguntar("Stock mínimo (>= 0): "));
                    
                    if (precio <= 0 || existencia < 0 || stock_minimo < 0) throw new Error("Valores numéricos inválidos.");
                    
                    gestor.registrarProducto(new Producto(codigo, nombre, categoria, precio, existencia, stock_minimo));
                    console.log("✅ Producto registrado exitosamente.");
                    break;
                }
                case "2": {
                    const codigo = await preguntar("Código del producto a modificar: ");
                    const p = gestor.consultarProducto(codigo);
                    console.log(`Modificando: ${p.nombre} (Deje vacío para conservar valor)`);
                    
                    const nombre = await preguntar(`Nuevo nombre [${p.nombre}]: `);
                    const categoria = await preguntar(`Nueva categoría [${p.categoria}]: `);
                    const precioStr = await preguntar(`Nuevo precio [${p.precio_unitario}]: `);
                    const minStr = await preguntar(`Nuevo stock mínimo [${p.stock_minimo}]: `);

                    gestor.modificarProducto(codigo, {
                        nombre: nombre || undefined,
                        categoria: categoria || undefined,
                        precio_unitario: precioStr ? parseFloat(precioStr) : undefined,
                        stock_minimo: minStr ? parseInt(minStr) : undefined
                    });
                    console.log("✅ Producto modificado.");
                    break;
                }
                case "3": {
                    const codigo = await preguntar("Código: ");
                    const p = gestor.consultarProducto(codigo);
                    console.log(`\n--- Detalle ---`);
                    console.log(`Código: ${p.codigo} | Nombre: ${p.nombre}`);
                    console.log(`Categoría: ${p.categoria} | Precio: $${p.precio_unitario.toFixed(2)}`);
                    console.log(`Existencia: ${p.existencia} | Mínimo: ${p.stock_minimo}`);
                    break;
                }
                case "4": {
                    const term = await preguntar("Término de búsqueda: ");
                    const res = gestor.buscarProductos(term);
                    console.log(`\n--- Resultados (${res.length}) ---`);
                    res.forEach(p => console.log(`${p.codigo} | ${p.nombre} | ${p.categoria} | Exist: ${p.existencia}`));
                    break;
                }
                case "5": {
                    const codigo = await preguntar("Código: ");
                    const cant = parseInt(await preguntar("Cantidad a ingresar: "));
                    const motivo = await preguntar("Motivo: ");
                    const mov = gestor.registrarMovimiento(codigo, "ENTRADA", cant, motivo);
                    console.log(`✅ Entrada registrada. Nueva existencia: ${mov.existencia_resultante}`);
                    break;
                }
                case "6": {
                    const codigo = await preguntar("Código: ");
                    const cant = parseInt(await preguntar("Cantidad a retirar: "));
                    const motivo = await preguntar("Motivo: ");
                    const mov = gestor.registrarMovimiento(codigo, "SALIDA", cant, motivo);
                    console.log(`✅ Salida registrada. Nueva existencia: ${mov.existencia_resultante}`);
                    break;
                }
                case "7": {
                    const alertas = [...gestor.reporteAgotados(), ...gestor.reporteBajoInventario()];
                    console.log("\n--- ALERTAS ACTUALES ---");
                    if (alertas.length === 0) console.log("Todo el inventario está por encima del stock mínimo.");
                    alertas.forEach(p => {
                        const status = p.existencia === 0 ? "AGOTADO" : "BAJO INVENTARIO";
                        console.log(`[${status}] ${p.codigo} - ${p.nombre}: Existencia ${p.existencia} (Mínimo: ${p.stock_minimo})`);
                    });
                    break;
                }
                case "8": {
                    const cod = await preguntar("Filtrar por código (Enter para todos): ");
                    const tipo = await preguntar("Filtrar por tipo ENTRADA/SALIDA (Enter para todos): ");
                    const movs = gestor.obtenerHistorial(cod || null, tipo.toUpperCase() || null);
                    console.log(`\n--- Historial (${movs.length}) ---`);
                    movs.forEach(m => console.log(`${m.fecha_hora.slice(0, 19)} | ${m.tipo} | ${m.codigo_producto} | Cant: ${m.cantidad} | ${m.motivo}`));
                    break;
                }
                case "9": {
                    const { total, categorias } = gestor.calcularValorInventario();
                    console.log(`\n--- Valorización ---`);
                    console.log(`Valor Total: $${total.toFixed(2)}`);
                    Object.entries(categorias).forEach(([cat, val]) => {
                        console.log(`  - ${cat}: $${val.toFixed(2)}`);
                    });
                    break;
                }
                case "10": {
                    const crit = await preguntar("Ordenar por (precio/existencia/categoria): ");
                    const descStr = await preguntar("¿Descendente? (S/N): ");
                    const res = gestor.ordenarProductos(crit.toLowerCase(), descStr.toUpperCase() === 'S');
                    console.log(`\n--- Productos Ordenados ---`);
                    res.forEach(p => console.log(`${p.codigo} | ${p.nombre} | $${p.precio_unitario} | Exist: ${p.existencia}`));
                    break;
                }
                case "11": {
                    console.log("\n1. Disponibles | 2. Agotados | 3. Bajo Inventario | 4. Mayor Valor");
                    const subop = await preguntar("Seleccione reporte: ");
                    let res = [];
                    if (subop === "1") res = gestor.reporteDisponibles();
                    else if (subop === "2") res = gestor.reporteAgotados();
                    else if (subop === "3") res = gestor.reporteBajoInventario();
                    else if (subop === "4") res = gestor.reporteMayorValor();
                    
                    console.log(`\n--- Resultados (${res.length}) ---`);
                    res.forEach(p => console.log(`${p.codigo} | ${p.nombre} | Exist: ${p.existencia} | Valor: $${p.valorTotal.toFixed(2)}`));
                    break;
                }
                case "12": {
                    console.log("\nProcesando lote asíncrono...");
                    const lote = [
                        { codigo: "PROD-001", tipo: "ENTRADA", cantidad: 10, motivo: "Lote asíncrono" },
                        { codigo: "PROD-002", tipo: "SALIDA", cantidad: 5, motivo: "Lote asíncrono" },
                        { codigo: "PROD-003", tipo: "SALIDA", cantidad: 9999, motivo: "Falla forzada" }
                    ];
                    const res = await gestor.procesarLote(lote);
                    res.forEach(r => {
                        if (r.status === "OK") console.log(`[ÉXITO] ${r.detalle.tipo} de ${r.detalle.cantidad} en ${r.detalle.codigo_producto}`);
                        else console.log(`[RECHAZADO] ${r.movimiento.codigo}: ${r.detalle}`);
                    });
                    break;
                }
                case "13": {
                    console.log("\n1. Exportar Productos JSON | 2. Exportar Productos CSV | 3. Exportar Movimientos JSON");
                    const subop = await preguntar("Seleccione: ");
                    const arrProds = Array.from(gestor.productos.values());
                    if (subop === "1") {
                        await DB.guardarProductosJSON(arrProds, "productos_export.json");
                        console.log("✅ Exportado a productos_export.json");
                    } else if (subop === "2") {
                        await DB.exportarProductosCSV(arrProds, "productos_export.csv");
                        console.log("✅ Exportado a productos_export.csv");
                    } else if (subop === "3") {
                        await DB.guardarMovimientosJSON(gestor.movimientos, "movimientos_export.json");
                        console.log("✅ Exportado a movimientos_export.json");
                    }
                    break;
                }
                case "14": {
                    console.log("\n--- BENCHMARK ---");
                    const archivos = ["inventario_pequeno.json", "inventario_mediano.json", "inventario_grande.json"];
                    for (const archivo of archivos) {
                        const filepath = path.join(DATOS_DIR, archivo);
                        const prods = await DB.cargarProductosJSON(filepath);
                        const lote = await DB.cargarLoteMovimientosJSON(filepath);
                        
                        if (prods.length === 0) continue;

                        const gTemp = new GestorInventario();
                        prods.forEach(p => gTemp.registrarProducto(new Producto(p.codigo, p.nombre, p.categoria, p.precio_unitario, p.existencia, p.stock_minimo)));
                        
                        const inicio = performance.now();
                        await gTemp.procesarLote(lote);
                        const fin = performance.now();
                        
                        console.log(`[+] ${archivo} -> Productos: ${prods.length}, Movimientos: ${lote.length}, Tiempo: ${(fin - inicio).toFixed(2)} ms`);
                    }
                    break;
                }
                case "15": {
                    console.log("Saliendo del sistema políglota...");
                    rl.close();
                    return;
                }
                default:
                    console.log("Opción inválida.");
            }
        } catch (error) {
            console.log(`\n❌ ERROR: ${error.message}`);
        }
        await pausar();
    }
};

menu();
import fs from 'fs/promises';

export const cargarProductosJSON = async (filepath) => {
    try {
        const data = await fs.readFile(filepath, 'utf-8');
        const json = JSON.parse(data);
        return json.productos || [];
    } catch (error) {
        console.warn(`No se pudo leer el archivo ${filepath}. Inventario inicial vacío.`);
        return [];
    }
};

export const cargarLoteMovimientosJSON = async (filepath) => {
    try {
        const data = await fs.readFile(filepath, 'utf-8');
        const json = JSON.parse(data);
        return json.movimientos_lote || [];
    } catch (error) {
        return [];
    }
};

export const guardarProductosJSON = async (productos, filepath) => {
    const data = JSON.stringify({ productos }, null, 4);
    await fs.writeFile(filepath, data, 'utf-8');
};

export const guardarMovimientosJSON = async (movimientos, filepath) => {
    const data = JSON.stringify({ movimientos }, null, 4);
    await fs.writeFile(filepath, data, 'utf-8');
};

export const exportarProductosCSV = async (productos, filepath) => {
    const cabecera = "codigo,nombre,categoria,precio_unitario,existencia,stock_minimo\n";
    const filas = productos.map(p => 
        `${p.codigo},${p.nombre},${p.categoria},${p.precio_unitario},${p.existencia},${p.stock_minimo}`
    ).join("\n");
    
    await fs.writeFile(filepath, cabecera + filas, 'utf-8');
};
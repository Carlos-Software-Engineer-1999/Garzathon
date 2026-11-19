import json
import csv
from modelos import Producto, Movimiento

def guardar_productos_json(productos, filepath):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump([p.to_dict() for p in productos], f, indent=4, ensure_ascii=False)

def cargar_productos_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
        return [Producto.from_dict(d) for d in data]

def guardar_movimientos_json(movimientos, filepath):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump([m.to_dict() for m in movimientos], f, indent=4, ensure_ascii=False)

def cargar_movimientos_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
        return [Movimiento.from_dict(d) for d in data]

def exportar_productos_csv(productos, filepath):
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["codigo", "nombre", "categoria", "precio_unitario", "existencia", "stock_minimo"])
        for p in productos:
            writer.writerow([p.codigo, p.nombre, p.categoria, p.precio_unitario, p.existencia, p.stock_minimo])
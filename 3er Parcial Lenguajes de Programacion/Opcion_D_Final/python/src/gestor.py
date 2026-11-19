from datetime import datetime
import uuid
from excepciones import (
    InventarioError, ProductoNoEncontradoError, 
    ProductoDuplicadoError, StockInsuficienteError
)
from modelos import Producto, Movimiento

class GestorInventario:
    def __init__(self):
        self.productos = {}  # Diccionario codigo -> Producto
        self.movimientos = []

    def registrar_producto(self, producto):
        if producto.codigo in self.productos:
            raise ProductoDuplicadoError(f"El código {producto.codigo} ya está registrado.")
        self.productos[producto.codigo] = producto

    def modificar_producto(self, codigo, nombre=None, categoria=None, precio_unitario=None, stock_minimo=None):
        if codigo not in self.productos:
            raise ProductoNoEncontradoError(f"Producto {codigo} no encontrado.")
        prod = self.productos[codigo]
        if nombre is not None: prod.nombre = nombre
        if categoria is not None: prod.categoria = categoria
        if precio_unitario is not None: prod.precio_unitario = float(precio_unitario)
        if stock_minimo is not None: prod.stock_minimo = int(stock_minimo)
        return prod

    def consultar_producto(self, codigo):
        if codigo not in self.productos:
            raise ProductoNoEncontradoError(f"Producto {codigo} no encontrado.")
        return self.productos[codigo]

    def buscar_productos(self, termino):
        termino = termino.lower()
        return [p for p in self.productos.values() 
                if termino in p.nombre.lower() or termino in p.categoria.lower()]

    def registrar_movimiento(self, codigo, tipo, cantidad, motivo):
        if codigo not in self.productos:
            raise ProductoNoEncontradoError(f"Producto {codigo} no existe.")
        
        prod = self.productos[codigo]
        cantidad = int(cantidad)
        
        if cantidad <= 0:
            raise InventarioError("La cantidad debe ser mayor a 0.")
            
        if tipo == "SALIDA" and prod.existencia < cantidad:
            raise StockInsuficienteError(
                f"Stock insuficiente para {codigo}. Disponible: {prod.existencia}, Solicitado: {cantidad}"
            )
        
        if tipo == "ENTRADA":
            prod.existencia += cantidad
        elif tipo == "SALIDA":
            prod.existencia -= cantidad
        else:
            raise InventarioError("Tipo de movimiento inválido (use ENTRADA o SALIDA).")

        mov = Movimiento(
            id_movimiento=str(uuid.uuid4()),
            fecha_hora=datetime.now().isoformat(),
            codigo_producto=codigo,
            tipo=tipo,
            cantidad=cantidad,
            motivo=motivo,
            existencia_resultante=prod.existencia
        )
        self.movimientos.append(mov)
        return mov

    def procesar_lote_movimientos(self, lote):
        resultados = []
        for mov_data in lote:
            try:
                mov = self.registrar_movimiento(
                    mov_data["codigo"], mov_data["tipo"], 
                    mov_data["cantidad"], mov_data["motivo"]
                )
                resultados.append({"status": "OK", "detalle": mov.to_dict()})
            except Exception as e:
                resultados.append({"status": "ERROR", "detalle": str(e), "movimiento": mov_data})
        return resultados

    def obtener_alertas_bajo_inventario(self):
        return [p for p in self.productos.values() if p.existencia <= p.stock_minimo or p.existencia == 0]

    def obtener_historial(self, codigo=None, tipo=None):
        result = self.movimientos
        if codigo:
            result = [m for m in result if m.codigo_producto == codigo]
        if tipo:
            result = [m for m in result if m.tipo == tipo]
        return result

    def calcular_valor_inventario(self):
        total = sum(p.precio_unitario * p.existencia for p in self.productos.values())
        categorias = {}
        for p in self.productos.values():
            cat = p.categoria
            val = p.precio_unitario * p.existencia
            categorias[cat] = categorias.get(cat, 0) + val
        return total, categorias

    def ordenar_productos(self, criterio="precio", descendente=False):
        if criterio == "precio":
            key_func = lambda p: p.precio_unitario
        elif criterio == "existencia":
            key_func = lambda p: p.existencia
        elif criterio == "categoria":
            key_func = lambda p: p.categoria
        else:
            raise InventarioError("Criterio de ordenamiento inválido.")
        return sorted(self.productos.values(), key=key_func, reverse=descendente)

    def reporte_disponibles(self):
        return [p for p in self.productos.values() if p.existencia > 0]

    def reporte_agotados(self):
        return [p for p in self.productos.values() if p.existencia == 0]

    def reporte_bajo_inventario(self):
        return [p for p in self.productos.values() if 0 < p.existencia <= p.stock_minimo]

    def reporte_mayor_valor(self, top_n=5):
        prod_valor = [(p, p.precio_unitario * p.existencia) for p in self.productos.values()]
        prod_valor.sort(key=lambda x: x[1], reverse=True)
        return prod_valor[:top_n]
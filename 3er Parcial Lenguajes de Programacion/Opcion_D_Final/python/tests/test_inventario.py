import unittest
import sys
import os

# Ajustar ruta para que encuentre la carpeta src
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.gestor import GestorInventario
from src.modelos import Producto
from src.excepciones import (
    StockInsuficienteError, ProductoDuplicadoError, 
    ProductoNoEncontradoError
)

class TestInventario(unittest.TestCase):

    def setUp(self):
        self.gestor = GestorInventario()
        self.prod1 = Producto("P001", "Laptop", "Electrónica", 1000.0, 10, 2)
        self.prod2 = Producto("P002", "Mouse", "Electrónica", 20.0, 5, 3)
        self.gestor.registrar_producto(self.prod1)
        self.gestor.registrar_producto(self.prod2)

    def test_registrar_producto_exitoso(self):
        self.assertEqual(len(self.gestor.productos), 2)
        
    def test_registrar_producto_duplicado(self):
        with self.assertRaises(ProductoDuplicadoError):
            self.gestor.registrar_producto(Producto("P001", "Dup", "Cat", 10.0, 1, 1))

    def test_movimiento_entrada(self):
        self.gestor.registrar_movimiento("P001", "ENTRADA", 5, "Compra")
        self.assertEqual(self.gestor.consultar_producto("P001").existencia, 15)

    def test_movimiento_salida_exitosa(self):
        self.gestor.registrar_movimiento("P001", "SALIDA", 3, "Venta")
        self.assertEqual(self.gestor.consultar_producto("P001").existencia, 7)

    def test_movimiento_salida_stock_insuficiente(self):
        with self.assertRaises(StockInsuficienteError):
            self.gestor.registrar_movimiento("P001", "SALIDA", 15, "Venta masiva")

    def test_alertas_bajo_inventario(self):
        # P002 tiene stock 5 y minimo 3. Al restar 2, queda en 3 (debería alertar)
        self.gestor.registrar_movimiento("P002", "SALIDA", 2, "Venta") 
        alertas = self.gestor.obtener_alertas_bajo_inventario()
        self.assertEqual(len(alertas), 1)
        self.assertEqual(alertas[0].codigo, "P002")

if __name__ == '__main__':
    unittest.main()
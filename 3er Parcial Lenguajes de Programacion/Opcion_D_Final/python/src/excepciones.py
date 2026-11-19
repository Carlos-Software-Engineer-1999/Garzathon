class InventarioError(Exception):
    """Excepción base para errores del inventario."""
    pass

class ProductoNoEncontradoError(InventarioError):
    """Se lanza cuando un producto no existe en el sistema."""
    pass

class ProductoDuplicadoError(InventarioError):
    """Se lanza cuando se intenta registrar un código de producto existente."""
    pass

class StockInsuficienteError(InventarioError):
    """Se lanza cuando se intenta retirar más mercancía de la disponible."""
    pass
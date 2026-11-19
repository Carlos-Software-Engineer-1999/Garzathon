class Producto:
    def __init__(self, codigo, nombre, categoria, precio_unitario, existencia, stock_minimo):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio_unitario = float(precio_unitario)
        self.existencia = int(existencia)
        self.stock_minimo = int(stock_minimo)

    def to_dict(self):
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "categoria": self.categoria,
            "precio_unitario": self.precio_unitario,
            "existencia": self.existencia,
            "stock_minimo": self.stock_minimo
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["codigo"], data["nombre"], data["categoria"],
            data["precio_unitario"], data["existencia"], data["stock_minimo"]
        )

    def __str__(self):
        return f"{self.codigo} | {self.nombre} | {self.categoria} | ${self.precio_unitario:.2f} | Exist: {self.existencia} | Mín: {self.stock_minimo}"


class Movimiento:
    def __init__(self, id_movimiento, fecha_hora, codigo_producto, tipo, cantidad, motivo, existencia_resultante):
        self.id_movimiento = id_movimiento
        self.fecha_hora = fecha_hora
        self.codigo_producto = codigo_producto
        self.tipo = tipo
        self.cantidad = int(cantidad)
        self.motivo = motivo
        self.existencia_resultante = int(existencia_resultante)

    def to_dict(self):
        return self.__dict__

    @classmethod
    def from_dict(cls, data):
        return cls(**data)
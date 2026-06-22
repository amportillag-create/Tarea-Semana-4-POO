class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def mostrar_info(self):
        return f"{self.nombre} - ${self.precio}"

    def __str__(self):
        return f"Producto: {self.nombre} | Precio: ${self.precio}"
    
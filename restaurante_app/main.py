# Archivo principal del programa

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Crear restaurante
restaurante = Restaurante("Restaurante Sabor Andino")

# Crear productos
producto1 = Producto("Hamburguesa", 5.50)
producto2 = Producto("Pizza", 8.00)
producto3 = Producto("Jugo Natural", 2.50)

# Crear clientes
cliente1 = Cliente("Ana López", "0991234567")
cliente2 = Cliente("Carlos Pérez", "0987654321")

# Agregar productos al restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

# Agregar clientes al restaurante
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar información
print("=== SISTEMA DE GESTIÓN DE RESTAURANTE ===")
print(f"Nombre del restaurante: {restaurante.nombre}")

restaurante.mostrar_productos()
restaurante.mostrar_clientes()

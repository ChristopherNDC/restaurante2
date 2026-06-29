from modelos.cliente import cliente
from modelos.producto import producto
from servicios.restaurante import restaurante

producto1 = producto("Alitas BBQ", 8.50, "Comida", True)
producto2 = producto("Salchipapa", 2.00, "Comida", True)
producto3 = producto("Soda", 1.25, "Bebida", True)

cliente1 = cliente("Christopher Delgado", "1986502976", "0274830165",True)
cliente2 = cliente("Nicolas Capelo", "1075362894", "0972815394", True)

restaurante = restaurante()

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)
print("Bienvenido al restaurante")
restaurante.mostrar_clientes()
print("Seleccione una opción:")
restaurante.mostrar_productos()


if __name__ == "__main__":
    pass


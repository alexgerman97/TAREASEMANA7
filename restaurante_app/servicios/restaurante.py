class Restaurante:
    """Administra los productos y clientes del restaurante."""

    def __init__(self):
        self.productos = []
        self.clientes = []

    # Métodos relacionados con los productos

    def registrar_producto(self, producto):
        self.productos.append(producto)

    def listar_productos(self):
        return self.productos

    def buscar_producto(self, nombre):
        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                return producto

        return None

    # Métodos relacionados con los clientes

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def listar_clientes(self):
        return self.clientes

    def buscar_cliente(self, id_cliente):
        for cliente in self.clientes:
            if cliente.id_cliente.lower() == id_cliente.lower():
                return cliente

        return None
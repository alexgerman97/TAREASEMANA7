from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu():
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("----------------------------------------")
    print("4. Registrar cliente")
    print("5. Listar clientes")
    print("6. Buscar cliente")
    print("----------------------------------------")
    print("7. Salir")


def registrar_producto(restaurante):
    print("\n--- REGISTRAR PRODUCTO ---")

    try:
        nombre = input("Ingrese el nombre del producto: ")
        categoria = input("Ingrese la categoría: ")
        precio = float(input("Ingrese el precio: "))

        respuesta = input(
            "¿El producto está disponible? (s/n): "
        ).lower()

        disponible = respuesta == "s"

        producto = Producto(
            nombre,
            categoria,
            precio,
            disponible
        )

        restaurante.registrar_producto(producto)

        print("Producto registrado correctamente.")

    except ValueError as error:
        print(f"Error: {error}")


def listar_productos(restaurante):
    print("\n--- LISTA DE PRODUCTOS ---")

    productos = restaurante.listar_productos()

    if not productos:
        print("No existen productos registrados.")
        return

    for producto in productos:
        print(producto.mostrar_informacion())


def buscar_producto(restaurante):
    print("\n--- BUSCAR PRODUCTO ---")

    nombre = input("Ingrese el nombre del producto: ")

    producto = restaurante.buscar_producto(nombre)

    if producto:
        print("Producto encontrado:")
        print(producto.mostrar_informacion())
    else:
        print("Producto no encontrado.")


def registrar_cliente(restaurante):
    print("\n--- REGISTRAR CLIENTE ---")

    nombre = input("Ingrese el nombre del cliente: ")
    correo = input("Ingrese el correo: ")
    id_cliente = input("Ingrese el identificador: ")

    cliente = Cliente(
        nombre,
        correo,
        id_cliente
    )

    restaurante.registrar_cliente(cliente)

    print("Cliente registrado correctamente.")


def listar_clientes(restaurante):
    print("\n--- LISTA DE CLIENTES ---")

    clientes = restaurante.listar_clientes()

    if not clientes:
        print("No existen clientes registrados.")
        return

    for cliente in clientes:
        print(cliente.mostrar_informacion())


def buscar_cliente(restaurante):
    print("\n--- BUSCAR CLIENTE ---")

    id_cliente = input(
        "Ingrese el identificador del cliente: "
    )

    cliente = restaurante.buscar_cliente(id_cliente)

    if cliente:
        print("Cliente encontrado:")
        print(cliente.mostrar_informacion())
    else:
        print("Cliente no encontrado.")


def main():
    restaurante = Restaurante()

    while True:
        mostrar_menu()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_producto(restaurante)

        elif opcion == "2":
            listar_productos(restaurante)

        elif opcion == "3":
            buscar_producto(restaurante)

        elif opcion == "4":
            registrar_cliente(restaurante)

        elif opcion == "5":
            listar_clientes(restaurante)

        elif opcion == "6":
            buscar_cliente(restaurante)

        elif opcion == "7":
            print("\nGracias por utilizar el sistema.")
            break

        else:
            print("\nOpción incorrecta. Intente nuevamente.")


if __name__ == "__main__":
    main()
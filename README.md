# Sistema de Restaurante

## Datos del estudiante

Nombre: Alex German Toaquiza Valiente

## Descripción del proyecto

Este proyecto consiste en el desarrollo de un sistema básico para la gestión de un restaurante utilizando Programación Orientada a Objetos en Python.

El sistema permite registrar, listar y buscar productos y clientes mediante un menú interactivo ejecutado desde la consola.

## Estructura del proyecto

El proyecto se encuentra organizado de forma modular mediante las carpetas modelos y servicios, además del archivo principal main.py.

- modelos/producto.py: contiene la clase Producto.
- modelos/cliente.py: contiene la clase Cliente.
- servicios/restaurante.py: contiene la clase Restaurante.
- main.py: contiene el menú interactivo y permite ejecutar el programa.

## Clase Producto y constructor

La clase Producto utiliza el constructor tradicional __init__() para crear objetos a partir de los datos ingresados por el usuario.

Cada producto contiene los atributos nombre, categoría, precio y disponibilidad.

## Uso de @property y @setter

En la clase Producto se utilizan los decoradores @property y @setter para controlar el acceso y modificación de los atributos.

Los setters permiten validar que el nombre y la categoría no estén vacíos y que el precio sea mayor que cero.

## Uso de @dataclass

La clase Cliente utiliza el decorador @dataclass.

Este decorador permite definir de forma más sencilla los atributos nombre, correo e identificador del cliente.

## Clase Restaurante

La clase Restaurante funciona como la capa de servicio del sistema.

Esta clase administra las listas de productos y clientes registrados y contiene métodos para registrar, listar y buscar información.

## Menú interactivo

El programa contiene un menú interactivo con las siguientes opciones:

1. Registrar producto.
2. Listar productos.
3. Buscar producto.
4. Registrar cliente.
5. Listar clientes.
6. Buscar cliente.
7. Salir.

Los datos son solicitados mediante la función input() y posteriormente son utilizados para crear los objetos correspondientes.

## Reflexión

La creación de objetos a partir de datos ingresados por el usuario permite comprender la relación entre la entrada de información, los constructores y la Programación Orientada a Objetos.

Además, la organización modular facilita la comprensión y mantenimiento del código, debido a que cada clase y archivo posee una responsabilidad específica dentro del sistema.
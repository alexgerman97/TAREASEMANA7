from dataclasses import dataclass


@dataclass
class Cliente:
    """Representa un cliente registrado en el restaurante."""

    nombre: str
    correo: str
    id_cliente: str

    def mostrar_informacion(self):
        return (
            f"ID: {self.id_cliente} | "
            f"Nombre: {self.nombre} | "
            f"Correo: {self.correo}"
        )
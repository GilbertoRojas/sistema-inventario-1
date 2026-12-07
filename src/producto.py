class Producto:
    def __init__(self, codigo: str, nombre: str, precio: float, existencia: int):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.existencia = existencia

    def mostrar_informacion(self) -> None:
        print(f"Codigo: {self.codigo}")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.precio:.2f}")
        print(f"Existencia: {self.existencia}")


if __name__ == "__main__":
    producto = Producto("P001", "Teclado", 349.90, 12)
    producto.mostrar_informacion()

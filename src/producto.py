class Producto:
    def __init__(
        self, codigo: str, nombre: str, precio: float, existencia: int,
        categoria: str = "",
    ):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.existencia = existencia
        self.categoria = categoria

    def mostrar_informacion(self) -> None:
        print(f"Codigo: {self.codigo}")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.precio:.2f}")
        print(f"Existencia: {self.existencia}")


def buscar_productos(productos: list[Producto], consulta: str) -> list[Producto]:
    termino = consulta.strip().casefold()
    if not termino:
        return []

    return [
        producto
        for producto in productos
        if any(
            termino in campo.casefold()
            for campo in (producto.nombre, producto.codigo, producto.categoria)
        )
    ]

if __name__ == "__main__":
    producto = Producto("P001", "Teclado", 349.90, 12, "Perifericos")
    producto.mostrar_informacion()
    print("Busqueda por categoria:", [p.nombre for p in buscar_productos([producto], "perifericos")])

if True
    pass

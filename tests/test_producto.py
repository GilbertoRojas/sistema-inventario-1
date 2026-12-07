import io
import unittest
from contextlib import redirect_stdout

from src.producto import Producto


class PruebasProducto(unittest.TestCase):
    def setUp(self):
        self.producto = Producto("P001", "Teclado", 350, 10)

    def obtener_salida(self):
        salida = io.StringIO()
        with redirect_stdout(salida):
            self.producto.mostrar_informacion()
        return salida.getvalue().splitlines()

    def test_CP01_crear_producto(self):
        self.assertEqual(self.producto.codigo, "P001")
        self.assertEqual(self.producto.nombre, "Teclado")
        self.assertEqual(self.producto.precio, 350)
        self.assertEqual(self.producto.existencia, 10)

    def test_CP02_mostrar_codigo(self):
        self.assertIn("Codigo: P001", self.obtener_salida())

    def test_CP03_mostrar_nombre(self):
        self.assertIn("Nombre: Teclado", self.obtener_salida())

    def test_CP04_mostrar_precio(self):
        self.assertIn("Precio: $350.00", self.obtener_salida())

    def test_CP05_mostrar_existencia(self):
        self.assertIn("Existencia: 10", self.obtener_salida())

    def test_CP06_mostrar_informacion_completa(self):
        self.assertCountEqual(
            self.obtener_salida(),
            ["Codigo: P001", "Nombre: Teclado", "Precio: $350.00", "Existencia: 10"],
        )

    def test_CP07_crear_otro_producto(self):
        segundo = Producto("P002", "Mouse", 180, 5)
        self.assertEqual(
            (segundo.codigo, segundo.nombre, segundo.precio, segundo.existencia),
            ("P002", "Mouse", 180, 5),
        )
        self.assertEqual(
            (self.producto.codigo, self.producto.nombre,
             self.producto.precio, self.producto.existencia),
            ("P001", "Teclado", 350, 10),
        )

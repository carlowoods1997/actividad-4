from abc import ABC, abstractmethod

# clase abstracta que representa un producto genérico
class Producto(ABC):
    def __init__(self, nombre: str, precio: float, cantidad: int):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def calcular_valor_inventario(self) -> float:
        return self.precio * self.cantidad

    def mostrar_info(self) -> None:
        pass

# subclase para productos electrónicos
class Electronico(Producto):
    def __init__(self, nombre: str, precio: float, cantidad: int, garantia: int):
        super().__init__(nombre, precio, cantidad)
        self.garantia = garantia

    def mostrar_info(self) -> None:
        print(f"Electrónico: {self.nombre} | Precio: ${self.precio} | "
              f"Cantidad: {self.cantidad} | Garantía: {self.garantia} meses")

# subclase para alimentos
class Alimento(Producto):
    def __init__(self, nombre: str, precio: float, cantidad: int, caducidad: str):
        super().__init__(nombre, precio, cantidad)
        self.caducidad = caducidad

    def mostrar_info(self) -> None:
        print(f"Alimento: {self.nombre} | Precio: ${self.precio} | "
              f"Cantidad: {self.cantidad} | Caducidad: {self.caducidad}")

# subclase para productos de ropa
class Ropa(Producto):
    def __init__(self, nombre: str, precio: float, cantidad: int, talla: str):
        super().__init__(nombre, precio, cantidad)
        self.talla = talla

    def mostrar_info(self) -> None:
        print(f"Ropa: {self.nombre} | Precio: ${self.precio} | "
              f"Cantidad: {self.cantidad} | Talla: {self.talla}")

# prueba del polimorfismo
def main():
    p1 = Electronico("Laptop", 15000, 5, 24)
    p2 = Alimento("Leche", 25, 100, "2026-04-15")
    p3 = Ropa("Camisa", 300, 50, "M")

    productos: list[Producto] = [p1, p2, p3]

    for p in productos:
        p.mostrar_info()  # Cada clase ejecuta su propia versión
        print(f"Valor en inventario: ${p.calcular_valor_inventario()}")
        print("-------------------------")

if __name__ == "__main__":
    main()
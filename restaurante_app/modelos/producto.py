class producto:
    def __init__(self, 
        nombre: str,
        precio: float,
        categoria: str
        ):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
    def mostrarinformacion(self)-> str:
        return
        f"Nombre: {self.nombre}\nPrecio: {self.precio}\nCategoria: {self.categoria}"
    
    def __str__(self) -> str:
        return f"{self.nombre} - ${self.precio:.2f} - {self.categoria}"
class cliente:
    
    def __init__(self, 
        nombre: str,
        cedula: str,
        telefono: str
        ):
        self.nombre = nombre
        self.cedula = cedula
        self.telefono = telefono
    def mostrarinformacion(self)-> str:
        return
        f"Nombre: {self.nombre}\nCedula: {self.cedula}\nTelefono: {self.telefono}"
    
    def __str__(self) -> str:
        return f"{self.nombre} {self.cedula} - {self.telefono}"
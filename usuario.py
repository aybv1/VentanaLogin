class Usuario:
    def __init__(self, contrasena: str, correo:str) -> None:
        self.__contrasena = contrasena
        self.__correo = correo

    @property
    def contrasena(self) -> str:
        return self.__contrasena

    @property
    def correo(self) -> str:   
        return self.__correo

    @correo.setter
    def correo(self, nuevo_correo: str) -> None:
        self.__correo = nuevo_correo

    @contrasena.setter
    def contrasena(self, nueva_contra: str) -> None:
        self.__contrasena = nueva_contra

    def __str__(self):
        return f"Usuario: {self.correo}"
    
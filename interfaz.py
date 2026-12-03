import tkinter as tk  # Interfaz gráfica estándar
from tkinter import ttk, messagebox  # Controles temáticos y diálogos

class VentanaLogin:
    """Interfaz sencilla de registro local en memoria."""

    def __init__(self, raiz):
        self.raiz = raiz  # Conservar referencia a la ventana principal
        self.raiz.title("Sistema de Login")
        self.raiz.geometry("690x440")

        # Variables enlazadas a los campos de captura.
        self.correo = tk.StringVar()
        self.contrasena = tk.StringVar()

        # Marco del formulario: organiza los controles de entrada.
        formulario = ttk.LabelFrame(raiz, text="Inicia sesión", padding=12)
        formulario.pack(fill="x", padx=15, pady=12)

        ttk.Label(formulario, text="Correo").grid(row=0, column=0, sticky="w")
        self.txt_correo = ttk.Entry(formulario, textvariable=self.correo, width=30)
        self.txt_correo.grid(row=0, column=1, padx=8, pady=5)

        ttk.Label(formulario, text="Contraseña").grid(row=1, column=0, sticky="w")
        self.txt_contrasena = ttk.Entry(formulario, textvariable=self.contrasena, width=30, show="*")
        self.txt_contrasena.grid(row=1, column=1, padx=8, pady=5)

        ttk.Button(formulario, text="Ingresar", command=self.intentar_ingreso).grid(
                       row=0, column=2, padx=12
                    )

    def intentar_ingreso(self):
        correo = self.correo.get()
        contrasena = self.contrasena.get()

    
if __name__ == "__main__":
        ventana = tk.Tk()  # Crear una sola raíz.
        app = VentanaLogin(ventana)  # Construir interfaz.
        ventana.mainloop()  # Procesar eventos.
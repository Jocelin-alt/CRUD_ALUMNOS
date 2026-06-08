import flet as ft
from conexion import conectar

def login_view(page: ft.Page):

    usuario = ft.TextField(label="Usuario", width=300)
    password = ft.TextField(
        label="Contraseña",
        password=True,
        can_reveal_password=True,
        width=300
    )

    mensaje = ft.Text("")

    def iniciar_sesion(e):
        try:
            conexion = conectar()
            cursor = conexion.cursor()

            sql = """
            SELECT * FROM usuarios
            WHERE usuario=%s AND password=%s
            """

            cursor.execute(
                sql,
                (usuario.value, password.value)
            )

            resultado = cursor.fetchone()

            if resultado:
                mensaje.value = "Inicio de sesión correcto"
            else:
                mensaje.value = "Usuario o contraseña incorrectos"

            page.update()

        except Exception as error:
            mensaje.value = f"Error: {error}"
            page.update()

    return ft.Column(
        [
            ft.Text(
                "Sistema CRUD Alumnos",
                size=30,
                weight="bold"
            ),

            usuario,
            password,

            ft.ElevatedButton(
                "Iniciar Sesión",
                on_click=iniciar_sesion
            ),

            mensaje
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER
    )
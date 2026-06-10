import flet as ft
from dashboard import dashboard_view

def main(page: ft.Page):

    page.title = "Sistema CRUD Alumnos"

    page.bgcolor = "#FEFBF2"

    page.window_width = 900
    page.window_height = 700

    page.scroll = "auto"

    page.add(
        dashboard_view(page)
    )

ft.app(target=main)
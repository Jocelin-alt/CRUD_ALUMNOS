import flet as ft

def dashboard_view(page: ft.Page):

    matricula = ft.TextField(label="Matrícula", width=250)

    apellido_paterno = ft.TextField(
        label="Apellido Paterno",
        width=250
    )

    apellido_materno = ft.TextField(
        label="Apellido Materno",
        width=250
    )

    nombres = ft.TextField(
        label="Nombre(s)",
        width=250
    )

    curp = ft.TextField(
        label="CURP",
        width=250,
        max_length=18
    )

    especialidad = ft.TextField(
        label="Especialidad",
        width=250
    )

    telefono = ft.TextField(
        label="Teléfono",
        width=250,
        max_length=10
    )

    ciudad = ft.TextField(
        label="Ciudad de Origen",
        width=250
    )

    estado = ft.Dropdown(
        label="Estado",
        width=250,
        options=[
            ft.dropdown.Option("Chihuahua"),
            ft.dropdown.Option("Sonora"),
            ft.dropdown.Option("Coahuila"),
            ft.dropdown.Option("Durango"),
            ft.dropdown.Option("Nuevo León")
        ]
    )

    deporte = ft.Dropdown(
        label="Disciplina Deportiva",
        width=250,
        options=[
            ft.dropdown.Option("Fútbol"),
            ft.dropdown.Option("Basquetbol"),
            ft.dropdown.Option("Voleibol"),
            ft.dropdown.Option("Atletismo")
        ]
    )

    return ft.Column(
        [
            ft.Text(
                "CRUD DE ALUMNOS",
                size=28,
                weight="bold"
            ),

            matricula,
            apellido_paterno,
            apellido_materno,
            nombres,
            curp,
            especialidad,
            telefono,
            ciudad,
            estado,
            deporte,

            ft.Row(
                [
                    ft.ElevatedButton("Guardar"),
                    ft.ElevatedButton("Buscar"),
                    ft.ElevatedButton("Modificar"),
                    ft.ElevatedButton("Eliminar")
                ]
            )
        ],
        scroll=ft.ScrollMode.AUTO
    )
import flet as ft
from conexion import conectar 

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
    def guardar(e): 
            conexion = conectar()
            cursor = conexion.cursor()

            sql = """ 
            INSERT INTO alumnos(
            matricula,
            apellido_paterno,
            apellido_materno,
            nombres,
            curp,
            especialidad,
            telefono,
            ciudad_origen,
            estado,
            deporte
     )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(
                sql, 
                (
                       matricula.value,
                         apellido_paterno.value, 
                         apellido_materno.value, 
                         nombres.value,
                         curp.value,
                         especialidad.value,
                         telefono.value,
                         ciudad.value,
                         estado.value,
                         deporte.value
                )
                       
                 
                  )
            

            conexion.commit()

            conexion.close()

            print("Alumno guardado correctamente")

            def buscar(e):
                 print("BOTON BUSCAR FUNCIONA")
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
                    ft.ElevatedButton(
                        "Guardar",
                        on_click=guardar
                    ),
                    ft.ElevatedButton("Buscar", 
                                      on_click="buscar"),
                    ft.ElevatedButton("Modificar"),
                    ft.ElevatedButton("Eliminar")
                ]
            )
        ],
        scroll=ft.ScrollMode.AUTO
    )
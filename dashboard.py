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

    def mostrar_mensaje(texto):
     print(texto)

    def limpiar_campos():

        matricula.value = ""
        apellido_paterno.value = ""
        apellido_materno.value = ""
        nombres.value = ""
        curp.value = ""
        especialidad.value = ""
        telefono.value = ""
        ciudad.value = ""
        estado.value = None
        deporte.value = None

    def guardar(e):

        try:

            if not telefono.value.isdigit() or len(telefono.value) != 10:
                mostrar_mensaje("El teléfono debe tener 10 dígitos")
                return

            curp.value = curp.value.upper()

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
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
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

            mostrar_mensaje("Alumno guardado correctamente")

        except Exception as error:
            mostrar_mensaje(f"Error: {error}")

    def buscar(e):

        try:

            conexion = conectar()
            cursor = conexion.cursor()

            sql = """
            SELECT *
            FROM alumnos
            WHERE matricula=%s
            """

            cursor.execute(
                sql,
                (matricula.value,)
            )

            alumno = cursor.fetchone()

            conexion.close()

            if alumno:

                matricula.value = alumno[0]
                apellido_paterno.value = alumno[1]
                apellido_materno.value = alumno[2]
                nombres.value = alumno[3]
                curp.value = alumno[4]
                especialidad.value = alumno[5]
                telefono.value = alumno[6]
                ciudad.value = alumno[7]
                estado.value = alumno[8]
                deporte.value = alumno[9]

                mostrar_mensaje("Alumno encontrado")

            else:

                mostrar_mensaje("Alumno no encontrado")

            page.update()

        except Exception as error:
            mostrar_mensaje(f"Error: {error}")

    def modificar(e):

        try:

            conexion = conectar()
            cursor = conexion.cursor()

            sql = """
            UPDATE alumnos
            SET
                apellido_paterno=%s,
                apellido_materno=%s,
                nombres=%s,
                curp=%s,
                especialidad=%s,
                telefono=%s,
                ciudad_origen=%s,
                estado=%s,
                deporte=%s
            WHERE matricula=%s
            """

            cursor.execute(
                sql,
                (
                    apellido_paterno.value,
                    apellido_materno.value,
                    nombres.value,
                    curp.value.upper(),
                    especialidad.value,
                    telefono.value,
                    ciudad.value,
                    estado.value,
                    deporte.value,
                    matricula.value
                )
            )

            conexion.commit()
            conexion.close()

            mostrar_mensaje("Alumno actualizado correctamente")

        except Exception as error:
            mostrar_mensaje(f"Error: {error}")

    def eliminar(e):

        try:

            conexion = conectar()
            cursor = conexion.cursor()

            sql = """
            DELETE FROM alumnos
            WHERE matricula=%s
            """

            cursor.execute(
                sql,
                (matricula.value,)
            )

            conexion.commit()
            conexion.close()

            limpiar_campos()

            page.update()

            mostrar_mensaje("Alumno eliminado correctamente")

        except Exception as error:
            mostrar_mensaje(f"Error: {error}")

    return ft.Container(
        content=ft.Column(
            [
                ft.Image(
                    src="images/logo.jpg",
                    width=150,
                    height=150
                ),

        ft.Text(
            "sistema integral De Control Escolar y Deportivos",
            size=32,
            weight=ft.FontWeight.BOLD,
            text_align=ft.TextAlign.CENTER

        ),

       ft.Image(
            src="images/usuario.jpg",
            width=80,
            height=80
        ),

        ft.Text(
            "Gestiona la informacion academica y deportiva de los alumnos",
            size=12,
            weight=ft.FontWeight.BOLD,
            text_align=ft.TextAlign.CENTER
        ),

        ft.Row(
            [
                ft.Image(
                    src="images/alumno.jpg",
                    width=220,
                    height=220
                ),

                ft.Column(
                    [
                        matricula,
                        apellido_paterno,
                        apellido_materno,
                        nombres,
                        curp,
                        especialidad,
                        telefono,
                        ciudad,
                        estado,
                        deporte
                    ]
                )
            ],
            alignment=ft.CrossAxisAlignment.CENTER
        ),

                ft.Row(
                    [
                        ft.ElevatedButton(
                            "Guardar",
                            on_click=guardar
                        ),

                        ft.ElevatedButton(
                            "Buscar",
                            on_click=buscar
                        ),

                        ft.ElevatedButton(
                            "Modificar",
                            on_click=modificar
                        ),

                        ft.ElevatedButton(
                            "Eliminar",
                            on_click=eliminar
                        )
                    ]
                )
            ],
          horizontal_alignment=ft.CrossAxisAlignment.CENTER,
scroll=ft.ScrollMode.AUTO
        ),
        padding=20
    ) 
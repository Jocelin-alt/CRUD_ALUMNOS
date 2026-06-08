import mysql.connector

def conectar():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="crud123",
            database="bd_alumnos"
        )

        if conexion.is_connected():
            print("Conexión exitosa")

        return conexion

    except Exception as e:
        print("Error:", e)
        return None
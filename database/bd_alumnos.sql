CREATE DATABASE bd_alumnos;

USE bd_alumnos;

CREATE TABLE alumnos (
    matricula VARCHAR(20) PRIMARY KEY,
    apellido_paterno VARCHAR(50),
    apellido_materno VARCHAR(50),
    nombres VARCHAR(100),
    curp VARCHAR(18),
    especialidad VARCHAR(50),
    telefono VARCHAR(10),
    ciudad_origen VARCHAR(50),
    estado VARCHAR(50),
    deporte VARCHAR(50),
    foto VARCHAR(255)
);
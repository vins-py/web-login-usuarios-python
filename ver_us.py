import sqlite3
from pathlib import Path

ARCHIVO_BD = Path("usuarios.db")

if not ARCHIVO_BD.exists():
    print("No existe usuarios.db")
    exit()

conexion = sqlite3.connect(ARCHIVO_BD)
cursor = conexion.cursor()

cursor.execute("""
    SELECT id, nombre, correo, fecha_registro
    FROM usuarios
""")

usuarios = cursor.fetchall()

conexion.close()

print("----- USUARIOS REGISTRADOS -----")

if not usuarios:
    print("No hay usuarios registrados.")
else:
    for usuario in usuarios:
        id_usuario, nombre, correo, fecha_registro = usuario
        print(f"ID: {id_usuario} | Nombre: {nombre} | Correo: {correo} | Registro: {fecha_registro}")
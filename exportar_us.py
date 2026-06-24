import sqlite3
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment


ARCHIVO_BD = Path("usuarios.db")
ARCHIVO_EXCEL = Path("usuarios.xlsx")


def exportar_usuarios():
    if not ARCHIVO_BD.exists():
        print("No existe usuarios.db")
        return

    conexion = sqlite3.connect(ARCHIVO_BD)
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, nombre, correo, fecha_registro
        FROM usuarios
        ORDER BY id
    """)

    usuarios = cursor.fetchall()
    conexion.close()

    if not usuarios:
        print("No hay usuarios registrados.")
        return

    libro = Workbook()
    hoja = libro.active
    hoja.title = "Usuarios"

    encabezados = ["ID", "Nombre", "Correo", "Fecha de registro"]
    hoja.append(encabezados)

    for usuario in usuarios:
        hoja.append(usuario)

    for celda in hoja[1]:
        celda.font = Font(bold=True)
        celda.alignment = Alignment(horizontal="center")

    for columna in hoja.columns:
        ancho_maximo = 0
        letra = columna[0].column_letter

        for celda in columna:
            if celda.value is not None:
                ancho_maximo = max(ancho_maximo, len(str(celda.value)))

        hoja.column_dimensions[letra].width = ancho_maximo + 5

    libro.save(ARCHIVO_EXCEL)

    print("Excel creado correctamente.")
    print(f"Archivo generado: {ARCHIVO_EXCEL}")


exportar_usuarios()
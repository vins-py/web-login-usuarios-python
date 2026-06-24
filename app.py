import sqlite3
from pathlib import Path
from datetime import datetime
from functools import wraps

from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)

app.secret_key = "clave_secreta_solo_para_pruebas"

ARCHIVO_BD = Path("usuarios.db")


def conectar():
    return sqlite3.connect(ARCHIVO_BD)


def crear_tabla_usuarios():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            correo TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            fecha_registro TEXT NOT NULL
        )
    """)

    conexion.commit()
    conexion.close()


def usuario_logueado(funcion):
    @wraps(funcion)
    def envoltura(*args, **kwargs):
        if "usuario_id" not in session:
            return redirect(url_for("login"))
        return funcion(*args, **kwargs)

    return envoltura


def buscar_usuario_por_correo(correo):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, nombre, correo, password_hash
        FROM usuarios
        WHERE correo = ?
    """, (correo,))

    usuario = cursor.fetchone()
    conexion.close()

    return usuario


def buscar_usuario_por_id(usuario_id):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, nombre, correo, fecha_registro
        FROM usuarios
        WHERE id = ?
    """, (usuario_id,))

    usuario = cursor.fetchone()
    conexion.close()

    return usuario


@app.route("/")
def inicio():
    return render_template("inicio.html")


@app.route("/registro", methods=["GET", "POST"])
def registro():
    error = None
    mensaje = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip().title()
        correo = request.form.get("correo", "").strip().lower()
        password = request.form.get("password", "")
        confirmar = request.form.get("confirmar", "")

        try:
            if not nombre or not correo or not password or not confirmar:
                raise ValueError("Completa todos los campos.")

            if "@" not in correo:
                raise ValueError("Escribe un correo válido.")

            if len(password) < 6:
                raise ValueError("La contraseña debe tener mínimo 6 caracteres.")

            if password != confirmar:
                raise ValueError("Las contraseñas no coinciden.")

            usuario_existente = buscar_usuario_por_correo(correo)

            if usuario_existente:
                raise ValueError("Ese correo ya está registrado.")

            password_hash = generate_password_hash(password)
            fecha_registro = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            conexion = conectar()
            cursor = conexion.cursor()

            cursor.execute("""
                INSERT INTO usuarios (nombre, correo, password_hash, fecha_registro)
                VALUES (?, ?, ?, ?)
            """, (nombre, correo, password_hash, fecha_registro))

            conexion.commit()
            conexion.close()

            mensaje = "Usuario registrado correctamente. Ahora puedes iniciar sesión."

        except ValueError as problema:
            error = str(problema)

    return render_template("registro.html", error=error, mensaje=mensaje)


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        correo = request.form.get("correo", "").strip().lower()
        password = request.form.get("password", "")

        usuario = buscar_usuario_por_correo(correo)

        if not usuario:
            error = "Correo o contraseña incorrectos."
        else:
            usuario_id, nombre, correo_bd, password_hash = usuario

            if check_password_hash(password_hash, password):
                session["usuario_id"] = usuario_id
                session["usuario_nombre"] = nombre
                return redirect(url_for("panel"))
            else:
                error = "Correo o contraseña incorrectos."

    return render_template("login.html", error=error)


@app.route("/panel")
@usuario_logueado
def panel():
    usuario = buscar_usuario_por_id(session["usuario_id"])

    return render_template("panel.html", usuario=usuario)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    crear_tabla_usuarios()
    app.run(debug=True)
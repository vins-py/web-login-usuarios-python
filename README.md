Web con Login de Usuarios en Python

Este proyecto es una aplicación web local hecha con Python, Flask y SQLite.

Permite registrar usuarios, iniciar sesión, acceder a un panel privado, cerrar sesión y exportar los usuarios registrados a un archivo Excel.

Funciones principales

- Registro de usuarios desde una página web.
- Inicio de sesión con correo y contraseña.
- Protección de rutas privadas.
- Uso de sesiones para mantener al usuario conectado.
- Cierre de sesión.
- Almacenamiento de usuarios en SQLite.
- Contraseñas protegidas mediante hash.
- Exportación de usuarios registrados a Excel.
- Interfaz web sencilla con HTML y CSS.

Archivos principales

- "app.py": aplicación principal con Flask.
- "templates/inicio.html": página principal.
- "templates/registro.html": formulario para crear cuenta.
- "templates/login.html": formulario para iniciar sesión.
- "templates/panel.html": panel privado del usuario.
- "exportar_usuarios_excel.py": genera un Excel con los usuarios registrados.
- "requirements.txt": librerías necesarias.
- ".gitignore": evita subir archivos generados o sensibles.

Archivos generados automáticamente

Estos archivos se crean al usar el sistema y no deben subirse a GitHub:

- "usuarios.db": base de datos SQLite donde se guardan los usuarios.
- "usuarios.xlsx": archivo Excel generado con los usuarios registrados.

Tecnologías usadas

- Python
- Flask
- SQLite
- OpenPyXL
- HTML
- CSS
- Werkzeug Security

Cómo ejecutar el proyecto

Instalar dependencias:

python -m pip install -r requirements.txt

Ejecutar la aplicación:

python app.py

Abrir en el navegador:

http://127.0.0.1:5000

Cómo exportar usuarios a Excel

Después de registrar usuarios, ejecutar:

python exportar_usuarios_excel.py

Esto genera el archivo:

usuarios.xlsx

Objetivo del proyecto

Este proyecto fue creado para practicar desarrollo web con Python, manejo de usuarios, sesiones, contraseñas protegidas, bases de datos SQLite y exportación de información a Excel.

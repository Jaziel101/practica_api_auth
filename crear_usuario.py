from werkzeug.security import generate_password_hash
from db import crear_usuario_db

print("Iniciando creación de usuarios...")

if crear_usuario_db("admin", generate_password_hash("admin123"), "admin"):
    print("Usuario 'admin' creado con éxito.")
else:
    print("El usuario 'admin' ya existe o hubo un error.")

if crear_usuario_db("editor", generate_password_hash("editor123"), "editor"):
    print("Usuario 'editor' creado con éxito.")
else:
    print("El usuario 'editor' ya existe o hubo un error.")
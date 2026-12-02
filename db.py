import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return mysql.connector.connect(
        host=os.getenv('DB_HOST'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        database=os.getenv('DB_NAME')
    )

def obtener_usuario(username):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM usuarios WHERE username = %s", (username,))
    usuario = cursor.fetchone()
    cursor.close()
    conn.close()
    return usuario

def crear_usuario_db(username, password_hash, rol):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO usuarios (username, password_hash, rol) VALUES (%s, %s, %s)",
            (username, password_hash, rol)
        )
        conn.commit()
        return True
    except mysql.connector.Error:
        return False
    finally:
        cursor.close()
        conn.close()

def obtener_estudiantes():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM estudiantes")
    estudiantes = cursor.fetchall()
    cursor.close()
    conn.close()
    return estudiantes

def crear_estudiante(nombre, correo, carrera_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO estudiantes (nombre, correo, carrera_id) VALUES (%s, %s, %s)",
        (nombre, correo, carrera_id)
    )
    conn.commit()
    cursor.close()
    conn.close()

def editar_estudiante(id, nombre, correo, carrera_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE estudiantes SET nombre = %s, correo = %s, carrera_id = %s WHERE id = %s",
        (nombre, correo, carrera_id, id)
    )
    conn.commit()
    cursor.close()
    conn.close()

def eliminar_estudiante(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM estudiantes WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()

def existe_correo(correo, id_excluir=None):
    conn = get_connection()
    cursor = conn.cursor()
    if id_excluir:
        cursor.execute("SELECT id FROM estudiantes WHERE correo = %s AND id != %s", (correo, id_excluir))
    else:
        cursor.execute("SELECT id FROM estudiantes WHERE correo = %s", (correo,))
    existe = cursor.fetchone() is not None
    cursor.close()
    conn.close()
    return existe

def existe_carrera(carrera_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM carreras WHERE id = %s", (carrera_id,))
    existe = cursor.fetchone() is not None
    cursor.close()
    conn.close()
    return existe
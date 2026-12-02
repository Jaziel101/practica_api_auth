import os
import re
from datetime import timedelta
from flask import Flask, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token
from werkzeug.security import check_password_hash
from dotenv import load_dotenv

import db
from auth import rol_requerido

load_dotenv()
app = Flask(__name__)

app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(minutes=30)
jwt = JWTManager(app)

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Usuario y contraseña requeridos"}), 400

    usuario = db.obtener_usuario(username)
    
    if usuario and check_password_hash(usuario['password_hash'], password):
        token = create_access_token(
            identity=username, 
            additional_claims={"rol": usuario['rol']}
        )
        return jsonify({"access_token": token}), 200
    
    return jsonify({"error": "Credenciales incorrectas"}), 401

@app.route('/api/estudiantes', methods=['GET'])
def listar_estudiantes():
    estudiantes = db.obtener_estudiantes()
    return jsonify(estudiantes), 200

@app.route('/api/estudiantes', methods=['POST'])
@rol_requerido('editor', 'admin')
def crear_estudiante():
    data = request.get_json()
    nombre = data.get('nombre')
    correo = data.get('correo')
    carrera_id = data.get('carrera_id')

    if not nombre or not correo or not carrera_id:
        return jsonify({"error": "Todos los campos (nombre, correo, carrera_id) son obligatorios"}), 400
    
    if not re.match(r"[^@]+@[^@]+\.[^@]+", correo):
        return jsonify({"error": "Formato de correo inválido"}), 400

    if db.existe_correo(correo):
        return jsonify({"error": "El correo ya está registrado"}), 409

    if not db.existe_carrera(carrera_id):
        return jsonify({"error": "La carrera no existe"}), 404

    db.crear_estudiante(nombre, correo, carrera_id)
    return jsonify({"mensaje": "Estudiante creado exitosamente"}), 201

@app.route('/api/estudiantes/<int:id>', methods=['PUT'])
@rol_requerido('editor', 'admin')
def editar_estudiante(id):
    data = request.get_json()
    nombre = data.get('nombre')
    correo = data.get('correo')
    carrera_id = data.get('carrera_id')

    if not nombre or not correo or not carrera_id:
        return jsonify({"error": "Todos los campos son obligatorios"}), 400

    if not re.match(r"[^@]+@[^@]+\.[^@]+", correo):
        return jsonify({"error": "Formato de correo inválido"}), 400

    if db.existe_correo(correo, id_excluir=id):
        return jsonify({"error": "El correo ya pertenece a otro estudiante"}), 409

    if not db.existe_carrera(carrera_id):
        return jsonify({"error": "La carrera no existe"}), 404

    db.editar_estudiante(id, nombre, correo, carrera_id)
    return jsonify({"mensaje": "Estudiante actualizado exitosamente"}), 200

@app.route('/api/estudiantes/<int:id>', methods=['DELETE'])
@rol_requerido('admin')
def eliminar_estudiante(id):
    db.eliminar_estudiante(id)
    return jsonify({"mensaje": "Estudiante eliminado exitosamente"}), 200

if __name__ == '__main__':
    app.run(debug=True)
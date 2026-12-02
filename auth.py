from functools import wraps
from flask import jsonify
from flask_jwt_extended import verify_jwt_in_request, get_jwt

def rol_requerido(*roles_permitidos):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request() 
            claims = get_jwt()
            rol_usuario = claims.get("rol")
            
            if rol_usuario not in roles_permitidos:
                return jsonify({"error": "Acceso denegado. No tienes permisos suficientes."}), 403
                
            return fn(*args, **kwargs)
        return wrapper
    return decorator
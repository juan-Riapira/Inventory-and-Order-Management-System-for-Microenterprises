import requests, os
from flask import request, jsonify
from functools import wraps
from dotenv import load_dotenv

load_dotenv()

KEYCLOAK_URL = os.getenv("KEYCLOAK_SERVER_URL")
REALM = os.getenv("KEYCLOAK_REALM")

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            return jsonify({"error": "Token requerido"}), 401

        token = auth_header.split(" ")[1]
        introspect_url = f"{KEYCLOAK_URL}/realms/{REALM}/protocol/openid-connect/token/introspect"

        payload = {
            "token": token,
            "client_id": os.getenv("KEYCLOAK_CLIENT_ID"),
            "client_secret": os.getenv("KEYCLOAK_CLIENT_SECRET"),
        }

        response = requests.post(introspect_url, data=payload)

        if response.status_code != 200 or not response.json().get("active"):
            return jsonify({"error": "Token inválido o expirado"}), 401

        return f(*args, **kwargs)
    return decorated

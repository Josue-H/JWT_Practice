import jwt
import datetime
import time

SECRET_KEY = "SECREY_KEY_AUDITORIA_123456"

payload = {
    "carnet": "1990-21-17608",
    "nombre": "Josué Anibal Cochojil Hernández",
    "curso": "Seguridad y Auditoría de Sistemas",
    "seccion": "B",
    "exp": datetime.datetime.utcnow() + datetime.timedelta(seconds=10) 
}

token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
print("\nJWT generado n")
print(token, "\n")

print("Validación inicial")
clave_ingresada = input("Ingrese la clave: ")

try:
    decoded = jwt.decode(token, clave_ingresada, algorithms=["HS256"])
    print("Datos decodificados:", decoded, "\n")
except jwt.ExpiredSignatureError:
    print("Error: El token ha expirado\n")
except jwt.InvalidTokenError:
    print("Error: Clave incorrecta o token inválido\n")

print(">>> Esperando 12 segundos para que el token expire...")
time.sleep(12)

print("\nValidación después de expirar")
clave_ingresada = input("Ingrese la clave: ")

try:
    decoded = jwt.decode(token, clave_ingresada, algorithms=["HS256"])
    print("Datos decodificados:", decoded, "\n")
except jwt.ExpiredSignatureError:
    print("Error: El token ha expirado\n")
except jwt.InvalidTokenError:
    print("Error: Clave incorrecta o token inválido\n")

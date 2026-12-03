"""Utilidades criptográficas para hash y verificación de contraseñas."""

import hashlib
import hmac
import secrets

ITERACIONES_PBKDF2 = 600_000


def generar_hash(contrasena: str) -> str:
    """Genera un hash PBKDF2-SHA256 con sal aleatoria de 16 bytes."""
    sal = secrets.token_hex(16)
    clave = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        sal.encode("utf-8"),
        ITERACIONES_PBKDF2,
    ).hex()
    return f"pbkdf2_sha256${ITERACIONES_PBKDF2}${sal}${clave}"


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    """Verifica una contraseña contra un hash almacenado usando comparación constante."""
    partes = hash_guardado.split("$")
    if len(partes) != 4:
        return False
    algoritmo, iteraciones_texto, sal, clave_esperada = partes
    if algoritmo != "pbkdf2_sha256":
        return False
    try:
        iteraciones = int(iteraciones_texto)
    except ValueError:
        return False
    clave_calculada = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        sal.encode("utf-8"),
        iteraciones,
    ).hex()
    return hmac.compare_digest(clave_calculada, clave_esperada)

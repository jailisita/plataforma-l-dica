"""Funciones de hash y verificación de contraseñas con PBKDF2-SHA256."""

import hashlib
import hmac
import secrets

ALGORITMO = "pbkdf2_sha256"
ITERACIONES = 600_000


def generar_hash(contrasena: str) -> str:
    """Calcula un hash PBKDF2-SHA256 con sal aleatoria de 16 bytes."""
    sal = secrets.token_hex(16)
    derivado = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        sal.encode("utf-8"),
        ITERACIONES,
    )
    return f"{ALGORITMO}${ITERACIONES}${sal}${derivado.hex()}"


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    """Verifica una contraseña contra su hash guardado en tiempo constante."""
    try:
        algoritmo, iteraciones_str, sal, hash_hex = hash_guardado.split("$", 3)
        if algoritmo != ALGORITMO:
            return False
        iteraciones = int(iteraciones_str)
    except ValueError:
        return False

    derivado = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        sal.encode("utf-8"),
        iteraciones,
    )
    return hmac.compare_digest(derivado.hex(), hash_hex)

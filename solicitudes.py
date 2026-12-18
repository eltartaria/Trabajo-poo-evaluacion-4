"""Funciones auxiliares para realizar solicitudes HTTP de forma segura."""

import requests

TIMEOUT = 10


def respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa (2xx)."""
    return 200 <= respuesta.status_code < 300


def solicitar(metodo, url, **kwargs):
    """Ejecuta una solicitud HTTP y controla los fallos de conexión.

    Devuelve la respuesta, o None si no se pudo completar la solicitud
    (sin internet, tiempo agotado, etc.).
    """
    try:
        return requests.request(metodo, url, timeout=TIMEOUT, **kwargs)
    except requests.exceptions.Timeout:
        print("Error: la solicitud tardó demasiado en responder.")
    except requests.exceptions.ConnectionError:
        print("Error: no se pudo conectar con el servidor. Revise su conexión a internet.")
    except requests.exceptions.RequestException as error:
        print(f"Error inesperado al realizar la solicitud: {error}")
    return None

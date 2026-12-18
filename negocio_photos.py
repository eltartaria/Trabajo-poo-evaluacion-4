"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import photos_url
from auxiliares.solicitudes import respuesta_exitosa, solicitar


def get_photos(tabla: PrettyTable):
    """Carga las fotos en la tabla recibida y la devuelve."""
    respuesta = solicitar("GET", photos_url)

    if respuesta is None:
        return tabla

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ["Id", "Id Álbum", "Título", "URL", "Miniatura"]
        tabla.max_width = {
            "Id": 8,
            "Id Álbum": 10,
            "Título": 35,
            "URL": 35,
            "Miniatura": 35,
        }

        for photo in respuesta.json():
            tabla.add_row([
                photo["id"],
                photo["albumId"],
                photo["title"],
                photo["url"],
                photo["thumbnailUrl"],
            ])
    elif respuesta_exitosa(respuesta):
        print("La API no devolvió fotos.")
    else:
        print("No se pudieron obtener las fotos.")

    return tabla


def get_photo_by_id(photo_id):
    """Obtiene y devuelve una foto por su ID."""
    respuesta = solicitar("GET", f"{photos_url}/{photo_id}")

    if respuesta is None:
        return None

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f"La API no devolvió la foto {photo_id}.")
    else:
        print(f"No se pudo obtener la foto {photo_id}.")

    return None


def post_photo(album_id, title, url, thumbnail_url):
    """Crea una foto asociada al álbum indicado."""
    foto = {
        "albumId": album_id,
        "title": title,
        "url": url,
        "thumbnailUrl": thumbnail_url,
    }
    respuesta = solicitar("POST", photos_url, json=foto)

    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Foto creada con éxito:")
        if respuesta.content:
            print(f"Info de la foto: {respuesta.json()}")
    else:
        print("No se pudo crear la foto.")


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    """Actualiza los datos de una foto existente."""
    foto = {
        "albumId": album_id,
        "title": title,
        "url": url,
        "thumbnailUrl": thumbnail_url,
    }
    respuesta = solicitar("PUT", f"{photos_url}/{photo_id}", json=foto)

    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Foto actualizada con éxito:")
        if respuesta.content:
            print(f"Info de la foto: {respuesta.json()}")
    else:
        print("No se pudo actualizar la foto.")


def delete_photo(photo_id):
    """Elimina la foto indicada por su ID."""
    respuesta = solicitar("DELETE", f"{photos_url}/{photo_id}")

    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print(f"Foto {photo_id} eliminada con éxito.")
    else:
        print("No se pudo eliminar la foto.")
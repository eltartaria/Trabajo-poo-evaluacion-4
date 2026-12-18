"""Operaciones de negocio para el recurso comments de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import comments_url
from auxiliares.solicitudes import respuesta_exitosa, solicitar


def get_comments(tabla: PrettyTable):
    """Carga los comentarios en la tabla recibida y la devuelve."""
    respuesta = solicitar("GET", comments_url)

    if respuesta is None:
        return tabla

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ["Id", "Id Post", "Nombre", "Correo", "Comentario"]
        tabla.max_width = {
            "Id": 8,
            "Id Post": 10,
            "Nombre": 25,
            "Correo": 28,
            "Comentario": 70,
        }

        for comment in respuesta.json():
            tabla.add_row([
                comment["id"],
                comment["postId"],
                comment["name"],
                comment["email"],
                comment["body"],
            ])
    elif respuesta_exitosa(respuesta):
        print("La API no devolvió comentarios.")
    else:
        print("No se pudieron obtener los comentarios.")

    return tabla


def get_comment_by_id(comment_id):
    """Obtiene y devuelve un comentario por su ID."""
    respuesta = solicitar("GET", f"{comments_url}/{comment_id}")

    if respuesta is None:
        return None

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f"La API no devolvió el comentario {comment_id}.")
    else:
        print(f"No se pudo obtener el comentario {comment_id}.")

    return None


def post_comment(post_id, name, email, body):
    """Crea un comentario asociado a la publicación indicada."""
    comentario = {
        "postId": post_id,
        "name": name,
        "email": email,
        "body": body,
    }
    respuesta = solicitar("POST", comments_url, json=comentario)

    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Comentario creado con éxito:")
        if respuesta.content:
            print(f"Info del comentario: {respuesta.json()}")
    else:
        print("No se pudo crear el comentario.")


def update_comment(comment_id, post_id, name, email, body):
    """Actualiza los datos de un comentario existente."""
    comentario = {
        "postId": post_id,
        "name": name,
        "email": email,
        "body": body,
    }
    respuesta = solicitar("PUT", f"{comments_url}/{comment_id}", json=comentario)

    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Comentario actualizado con éxito:")
        if respuesta.content:
            print(f"Info del comentario: {respuesta.json()}")
    else:
        print("No se pudo actualizar el comentario.")


def delete_comment(comment_id):
    """Elimina el comentario indicado por su ID."""
    respuesta = solicitar("DELETE", f"{comments_url}/{comment_id}")

    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print(f"Comentario {comment_id} eliminado con éxito.")
    else:
        print("No se pudo eliminar el comentario.")
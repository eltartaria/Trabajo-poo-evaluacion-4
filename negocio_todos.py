"""Operaciones de negocio para el recurso todos de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import todos_url
from auxiliares.solicitudes import respuesta_exitosa, solicitar


def _a_booleano(valor):
    """Convierte la entrada del usuario (bool o texto) a un booleano real."""
    if isinstance(valor, bool):
        return valor
    return str(valor).strip().lower() in ("s", "si", "sí", "true", "1", "y", "yes")


def get_todos(tabla: PrettyTable):
    """Carga las tareas en la tabla recibida y la devuelve."""
    respuesta = solicitar("GET", todos_url)

    if respuesta is None:
        return tabla

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ["Id", "Id Usuario", "Título", "Completada"]
        tabla.max_width = {
            "Id": 10,
            "Id Usuario": 12,
            "Título": 70,
            "Completada": 12,
        }

        for todo in respuesta.json():
            tabla.add_row([
                todo["id"],
                todo["userId"],
                todo["title"],
                "Sí" if todo["completed"] else "No",
            ])
    elif respuesta_exitosa(respuesta):
        print("La API no devolvió tareas.")
    else:
        print("No se pudieron obtener las tareas.")

    return tabla


def get_todo_by_id(todo_id):
    """Obtiene y devuelve una tarea por su ID."""
    respuesta = solicitar("GET", f"{todos_url}/{todo_id}")

    if respuesta is None:
        return None

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f"La API no devolvió la tarea {todo_id}.")
    else:
        print(f"No se pudo obtener la tarea {todo_id}.")

    return None


def post_todo(user_id, title, completed):
    """Crea una tarea asociada al usuario indicado."""
    tarea = {
        "userId": user_id,
        "title": title,
        "completed": _a_booleano(completed),
    }
    respuesta = solicitar("POST", todos_url, json=tarea)

    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Tarea creada con éxito:")
        if respuesta.content:
            print(f"Info de la tarea: {respuesta.json()}")
    else:
        print("No se pudo crear la tarea.")


def update_todo(todo_id, user_id, title, completed):
    """Actualiza los datos de una tarea existente."""
    tarea = {
        "userId": user_id,
        "title": title,
        "completed": _a_booleano(completed),
    }
    respuesta = solicitar("PUT", f"{todos_url}/{todo_id}", json=tarea)

    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Tarea actualizada con éxito:")
        if respuesta.content:
            print(f"Info de la tarea: {respuesta.json()}")
    else:
        print("No se pudo actualizar la tarea.")


def delete_todo(todo_id):
    """Elimina la tarea indicada por su ID."""
    respuesta = solicitar("DELETE", f"{todos_url}/{todo_id}")

    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print(f"Tarea {todo_id} eliminada con éxito.")
    else:
        print("No se pudo eliminar la tarea.")
"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import users_url
from auxiliares.solicitudes import respuesta_exitosa, solicitar


def _formatear_direccion(address):
    """Formatea el objeto anidado address en un texto legible."""
    if not isinstance(address, dict):
        return str(address)
    calle = address.get("street", "")
    suite = address.get("suite", "")
    ciudad = address.get("city", "")
    cp = address.get("zipcode", "")
    return f"{calle}, {suite}, {ciudad} ({cp})".strip(", ")


def _formatear_empresa(company):
    """Formatea el objeto anidado company en un texto legible."""
    if not isinstance(company, dict):
        return str(company)
    nombre = company.get("name", "")
    lema = company.get("catchPhrase", "")
    return f"{nombre} - {lema}".strip(" -")


def get_users(tabla: PrettyTable):
    """Carga los usuarios en la tabla recibida y la devuelve."""
    respuesta = solicitar("GET", users_url)

    if respuesta is None:
        return tabla

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = [
            "Id",
            "Nombre",
            "Usuario",
            "Correo",
            "Dirección",
            "Teléfono",
            "Sitio Web",
            "Empresa",
        ]
        tabla.max_width = {
            "Id": 6,
            "Nombre": 20,
            "Usuario": 15,
            "Correo": 24,
            "Dirección": 30,
            "Teléfono": 18,
            "Sitio Web": 18,
            "Empresa": 25,
        }

        for user in respuesta.json():
            tabla.add_row([
                user["id"],
                user["name"],
                user["username"],
                user["email"],
                _formatear_direccion(user.get("address", {})),
                user["phone"],
                user["website"],
                _formatear_empresa(user.get("company", {})),
            ])
    elif respuesta_exitosa(respuesta):
        print("La API no devolvió usuarios.")
    else:
        print("No se pudieron obtener los usuarios.")

    return tabla


def get_user_by_id(user_id):
    """Obtiene y devuelve un usuario por su ID."""
    respuesta = solicitar("GET", f"{users_url}/{user_id}")

    if respuesta is None:
        return None

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f"La API no devolvió el usuario {user_id}.")
    else:
        print(f"No se pudo obtener el usuario {user_id}.")

    return None


def post_user(name, username, email, address, phone, website, company):
    """Crea un usuario con los campos y objetos anidados indicados."""
    usuario = {
        "name": name,
        "username": username,
        "email": email,
        "address": address,
        "phone": phone,
        "website": website,
        "company": company,
    }
    respuesta = solicitar("POST", users_url, json=usuario)

    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Usuario creado con éxito:")
        if respuesta.content:
            print(f"Info del usuario: {respuesta.json()}")
    else:
        print("No se pudo crear el usuario.")


def update_user(user_id, name, username, email, address, phone, website, company):
    """Actualiza los datos de un usuario existente."""
    usuario = {
        "name": name,
        "username": username,
        "email": email,
        "address": address,
        "phone": phone,
        "website": website,
        "company": company,
    }
    respuesta = solicitar("PUT", f"{users_url}/{user_id}", json=usuario)

    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Usuario actualizado con éxito:")
        if respuesta.content:
            print(f"Info del usuario: {respuesta.json()}")
    else:
        print("No se pudo actualizar el usuario.")


def delete_user(user_id):
    """Elimina el usuario indicado por su ID."""
    respuesta = solicitar("DELETE", f"{users_url}/{user_id}")

    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print(f"Usuario {user_id} eliminado con éxito.")
    else:
        print("No se pudo eliminar el usuario.")
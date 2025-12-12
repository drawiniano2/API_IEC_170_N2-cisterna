import requests
from prettytable import PrettyTable

from modelos import User
from datos import insertar_objeto, obtener_user_name, eliminar_objeto
from negocio import crear_geolocalizacion_db, crear_direccion_db, crear_compania_db


# =============================================================
#   OBTENER USERS DESDE API Y GUARDAR EN BD
# =============================================================
def obtener_users_api(url):
    respuesta = requests.get(url)
    if respuesta.status_code == 200:
        print("Solicitud correcta, procesando data Users...")
        usuarios = respuesta.json()

        for user in usuarios:
            # Crear GEO
            id_geo = crear_geolocalizacion_db(
                user['address']['geo']['lat'],
                user['address']['geo']['lng']
            )

            # Crear Address
            id_direccion = crear_direccion_db(
                user['address']['street'],
                user['address']['suite'],
                user['address']['city'],
                user['address']['zipcode'],
                id_geo
            )

            # Crear Company
            id_compania = crear_compania_db(
                user['company']['name'],
                user['company']['catchPhrase'],
                user['company']['bs']
            )

            # Crear User
            crear_user_db(
                user['name'],
                user['username'],
                user['email'],
                user['phone'],
                user['website'],
                id_direccion,
                id_compania
            )

    elif respuesta.status_code == 204:
        print("Consulta ejecutada correctamente, pero NO se han encontrado datos.")
    else:
        print(
            f"La solicitud falló con el siguiente código de error: {respuesta.status_code}"
        )


# =============================================================
#   CREAR USER VIA API
# =============================================================
def crear_user_api(url):
    nombre = input('Nombre: ')
    nombre_usuario = input('Usuario: ')
    correo = input('Correo: ')
    telefono = input('Celular: ')
    web = input('Web: ')

    user = {
        "name": nombre,
        "username": nombre_usuario,
        "email": correo,
        "phone": telefono,
        "website": web
    }

    respuesta = requests.post(url, data=user)
    print(f'{respuesta.text} {respuesta.status_code}')


# =============================================================
#   MODIFICAR USER VIA API
# =============================================================
def modificar_user_api(url):
    nombre = input('Nombre: ')
    nombre_usuario = input('Usuario: ')
    correo = input('Correo: ')
    telefono = input('Celular: ')
    web = input('Web: ')

    user = {
        "name": nombre,
        "username": nombre_usuario,
        "email": correo,
        "phone": telefono,
        "website": web
    }

    respuesta = requests.put(url, data=user)
    print(respuesta.text)


# =============================================================
#   ELIMINAR USER VIA API
# =============================================================
def eliminar_user_api(url):
    respuesta = requests.delete(url)
    print(respuesta.text)


# =============================================================
#   OPERACIONES CON DB LOCAL
# =============================================================
def buscar_user_db_name(nombre):
    """Busca un usuario por nombre en la DB."""
    if nombre != '':
        user = obtener_user_name(nombre)
        if user is not None:
            return user


def crear_user_db(nombre, nombre_usuario, correo, telefono, sitio_web, id_direccion, id_compania):
    """Crea usuario en la base de datos verificando duplicados por nombre."""
    user = buscar_user_db_name(nombre)

    if not user:
        nuevo_usuario = User(
            name=nombre,
            username=nombre_usuario,
            email=correo,
            phone=telefono,
            website=sitio_web,
            addressId=id_direccion,
            companyId=id_compania
        )
        try:
            id_usuario = insertar_objeto(nuevo_usuario)
            return id_usuario
        except Exception as error:
            print(f'Error al guardar al usuario: {error}')
    else:
        print('Usuario ya existe, no será agregado.')


# =============================================================
#   MODIFICAR USER EN BASE DE DATOS
# =============================================================
def modificar_user_db():
    nombre = input("Ingrese el nombre del usuario a modificar: ")

    usuario = buscar_user_db_name(nombre)
    if not usuario:
        print("Usuario no encontrado en la base de datos.")
        return

    print("\n=== Nuevos datos del usuario (ENTER para mantener) ===")

    nuevo_nombre = input(f"Nombre [{usuario.name}]: ") or usuario.name
    nuevo_username = input(f"Usuario [{usuario.username}]: ") or usuario.username
    nuevo_email = input(f"Correo [{usuario.email}]: ") or usuario.email
    nuevo_telefono = input(f"Teléfono [{usuario.phone}]: ") or usuario.phone
    nuevo_sitio = input(f"Website [{usuario.website}]: ") or usuario.website

    try:
        usuario.name = nuevo_nombre
        usuario.username = nuevo_username
        usuario.email = nuevo_email
        usuario.phone = nuevo_telefono
        usuario.website = nuevo_sitio

        insertar_objeto(usuario, update=True)  # tu ORM debe soportarlo
        print("Usuario actualizado correctamente.\n")

    except Exception as error:
        print(f"Error al modificar usuario: {error}")


# =============================================================
#   ELIMINAR USER EN BASE DE DATOS
# =============================================================
def eliminar_user_db(nombre):
    usuario = buscar_user_db_name(nombre)

    if not usuario:
        print("Usuario no encontrado, no se puede eliminar.")
        return

    try:
        eliminar_objeto(usuario)
        print("Usuario eliminado correctamente.\n")

    except Exception as error:
        print(f"Error al eliminar usuario: {error}")

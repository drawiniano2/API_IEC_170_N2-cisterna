# ============================================
# MAIN.PY — MENU PRINCIPAL DEL SISTEMA
# ============================================

from negocio.negocio_users import (
    obtener_users_api, 
    crear_user_api, 
    modificar_user_api, 
    eliminar_user_api,
    buscar_user_db_name
)

from negocio.negocio_posts import (
    obtener_posts_api,
    crear_post_db,
    listar_posts_db,
    modificar_post_db,
    eliminar_post_db
)

from negocio.negocio_addresses import (
    listar_direcciones_db
)

from negocio.negocio_companies import (
    listar_companias_db
)

from negocio.negocio_geos import (
    listado_geolocalizaciones_db
)


# URL BASE API JSONPLACEHOLDER
URL_USERS = "https://jsonplaceholder.typicode.com/users"
URL_POSTS = "https://jsonplaceholder.typicode.com/posts"


# ============================================
#             MENÚ PRINCIPAL
# ============================================

def mostrar_menu():
    print("\n==============================")
    print("      SISTEMA API – MYSQL     ")
    print("==============================")
    print("1. Obtener DATA API (GET) y Guardar en BD")
    print("2. Crear DATA vía API (POST)")
    print("3. Modificar DATA vía API (PUT)")
    print("4. Eliminar DATA vía API (DELETE)")
    print("5. Mostrar DATA almacenada en BD")
    print("0. Salir")
    print("==============================")



def menu_mostrar_bd():
    print("\n=== MOSTRAR INFORMACIÓN EN BD ===")
    print("1. Usuarios")
    print("2. Direcciones")
    print("3. Compañías")
    print("4. Geolocalizaciones")
    print("5. Posts")
    print("0. Volver")
    
    opcion = input("Seleccione: ")

    if opcion == "1":
        buscar = input("Buscar usuario por nombre: ")
        user = buscar_user_db_name(buscar)
        print(user if user else "Usuario no encontrado.")
    elif opcion == "2":
        listar_direcciones_db()
    elif opcion == "3":
        listar_companias_db()
    elif opcion == "4":
        listado_geolocalizaciones_db()
    elif opcion == "5":
        listar_posts_db()



# ============================================
#              EJECUCIÓN PRINCIPAL
# ============================================

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        # =========================================================
        # OBTENER DESDE API + GUARDAR DB (GET)
        # =========================================================
        if opcion == "1":
            print("\nObteniendo usuarios y posts desde API...")
            obtener_users_api(URL_USERS)
            obtener_posts_api(URL_POSTS)
            print("Datos obtenidos y guardados correctamente en BD.")

        # =========================================================
        # CREAR DATA VÍA API (POST)
        # =========================================================
        elif opcion == "2":
            print("\n=== CREAR DATA (POST) ===")
            print("1. Crear Usuario")
            print("2. Crear Post")
            tipo = input("Seleccione: ")

            if tipo == "1":
                crear_user_api(URL_USERS)
            elif tipo == "2":
                titulo = input("Título: ")
                contenido = input("Contenido: ")
                id_user = input("ID Usuario: ")
                payload = {
                    "title": titulo,
                    "body": contenido,
                    "userId": id_user
                }
                import requests
                r = requests.post(URL_POSTS, data=payload)
                print(f"Respuesta API: {r.status_code} - {r.text}")

        # =========================================================
        # MODIFICAR DATA VÍA API (PUT)
        # =========================================================
        elif opcion == "3":
            print("\n=== MODIFICAR DATA (PUT) ===")
            print("1. Modificar Usuario")
            print("2. Modificar Post")
            tipo = input("Seleccione: ")

            if tipo == "1":
                id_user = input("Ingrese ID a modificar: ")
                modificar_user_api(f"{URL_USERS}/{id_user}")
            elif tipo == "2":
                id_post = input("Ingrese ID del post a modificar: ")
                modificar_post_db()   # LOCAL
                # PUT API
                titulo = input("Nuevo título: ")
                contenido = input("Nuevo contenido: ")
                payload = {"title": titulo, "body": contenido}
                import requests
                r = requests.put(f"{URL_POSTS}/{id_post}", data=payload)
                print(f"Respuesta API: {r.status_code} - {r.text}")

        # =========================================================
        # ELIMINAR DATA VÍA API (DELETE)
        # =========================================================
        elif opcion == "4":
            print("\n=== ELIMINAR DATA (DELETE) ===")
            print("1. Eliminar Usuario")
            print("2. Eliminar Post")
            tipo = input("Seleccione: ")

            if tipo == "1":
                id_user = input("ID de usuario a eliminar: ")
                eliminar_user_api(f"{URL_USERS}/{id_user}")
            elif tipo == "2":
                id_post = input("ID de post a eliminar: ")
                eliminar_post_db()  # LOCAL
                import requests
                r = requests.delete(f"{URL_POSTS}/{id_post}")
                print(f"Respuesta API: {r.status_code} - {r.text}")

        # =========================================================
        # MOSTRAR BD
        # =========================================================
        elif opcion == "5":
            menu_mostrar_bd()

        elif opcion == "0":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida, intente nuevamente.")


# ============================================
# EJECUTAR MENÚ
# ============================================
if __name__ == "__main__":
    main()

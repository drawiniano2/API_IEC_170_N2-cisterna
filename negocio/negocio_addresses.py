from modelos import Address
from datos import insertar_objeto, obtener_address_id, obtener_listado_objetos, eliminar_objeto


# =============================================================
#   CREAR DIRECCIÓN EN BD
# =============================================================
def crear_direccion_db(calle, departamento, ciudad, codigo_postal, geolocalizacion):
    direccion = Address(
        street=calle,
        suite=departamento,
        city=ciudad,
        zipcode=codigo_postal,
        geoId=geolocalizacion
    )
    try:
        id_direccion = insertar_objeto(direccion)
        return id_direccion
    except Exception as error:
        print(f'Error al guardar la dirección: {error}')


# =============================================================
#   BUSCAR DIRECCIÓN POR ID
# =============================================================
def buscar_direccion_db(id_direccion):
    if id_direccion:
        direccion = obtener_address_id(id_direccion)
        if direccion:
            return direccion
        else:
            print("Dirección no encontrada.")
    return None


# =============================================================
#   LISTADO DE DIRECCIONES
# =============================================================
def listar_direcciones_db():
    direcciones = obtener_listado_objetos(Address)

    if not direcciones:
        print("No hay direcciones registradas.")
        return

    print("\n=== LISTADO DE DIRECCIONES ===")
    print("ID | Calle | Suite | Ciudad | Código Postal | GeoID")

    for d in direcciones:
        print(f"{d.id} | {d.street} | {d.suite} | {d.city} | {d.zipcode} | {d.geoId}")

    print("================================\n")


# =============================================================
#   MODIFICAR DIRECCIÓN EXISTENTE
# =============================================================
def modificar_direccion_db():
    id_direccion = input("Ingrese el ID de la dirección a modificar: ")

    direccion = buscar_direccion_db(id_direccion)
    if not direccion:
        return

    print("\n=== Nuevos datos de la dirección (ENTER para mantener) ===")

    nueva_calle = input(f"Calle [{direccion.street}]: ") or direccion.street
    nueva_suite = input(f"Departamento/Suite [{direccion.suite}]: ") or direccion.suite
    nueva_ciudad = input(f"Ciudad [{direccion.city}]: ") or direccion.city
    nuevo_codigo = input(f"Código Postal [{direccion.zipcode}]: ") or direccion.zipcode

    try:
        direccion.street = nueva_calle
        direccion.suite = nueva_suite
        direccion.city = nueva_ciudad
        direccion.zipcode = nuevo_codigo

        insertar_objeto(direccion, update=True)
        print("Dirección actualizada correctamente.\n")

    except Exception as error:
        print(f"Error al modificar dirección: {error}")


# =============================================================
#   ELIMINAR DIRECCIÓN
# =============================================================
def eliminar_direccion_db():
    id_direccion = input("Ingrese el ID de la dirección que desea eliminar: ")

    direccion = buscar_direccion_db(id_direccion)
    if not direccion:
        return

    try:
        eliminar_objeto(direccion)
        print("Dirección eliminada correctamente.\n")
    except Exception as error:
        print(f"Error al eliminar dirección: {error}")

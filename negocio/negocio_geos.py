from prettytable import PrettyTable
from modelos import Geo
from datos import insertar_objeto, obtener_listado_objetos, obtener_geo_id, eliminar_objeto


# =============================================================
#   LISTADO DE GEOLOCALIZACIONES
# =============================================================
def listado_geolocalizaciones_db():
    tabla_geolocalizaciones = PrettyTable()
    tabla_geolocalizaciones.field_names = ['N°', 'Latitud', 'Longitud']

    listado_geolocalizaciones = obtener_listado_objetos(Geo)

    if listado_geolocalizaciones:
        for geolocalizacion in listado_geolocalizaciones:
            tabla_geolocalizaciones.add_row(
                [geolocalizacion.id, geolocalizacion.lat, geolocalizacion.lng]
            )
        print(tabla_geolocalizaciones)
    else:
        print("No existen geolocalizaciones registradas.")


# =============================================================
#   CREAR GEOLOCALIZACIÓN
# =============================================================
def crear_geolocalizacion_db(latitud, longitud):
    geo = Geo(
        lat=latitud,
        lng=longitud
    )
    try:
        id_geo = insertar_objeto(geo)
        return id_geo
    except Exception as error:
        print(f'Error al guardar la geolocalización: {error}')


# =============================================================
#   BUSCAR GEOLOCALIZACIÓN POR ID
# =============================================================
def buscar_geolocalizacion_db(id_geo):
    if id_geo:
        geo = obtener_geo_id(id_geo)
        if geo:
            return geo
        else:
            print("Geolocalización no encontrada.")
    return None


# =============================================================
#   MODIFICAR GEOLOCALIZACIÓN
# =============================================================
def modificar_geolocalizacion_db():
    id_geo = input("Ingrese el ID de la geolocalización a modificar: ")

    geolocalizacion = buscar_geolocalizacion_db(id_geo)
    if not geolocalizacion:
        return

    print("\n=== Nuevos datos de la geolocalización (ENTER para mantener) ===")

    nueva_lat = input(f"Latitud [{geolocalizacion.lat}]: ") or geolocalizacion.lat
    nueva_lng = input(f"Longitud [{geolocalizacion.lng}]: ") or geolocalizacion.lng

    try:
        geolocalizacion.lat = nueva_lat
        geolocalizacion.lng = nueva_lng

        insertar_objeto(geolocalizacion, update=True)
        print("Geolocalización actualizada correctamente.\n")

    except Exception as error:
        print(f"Error al modificar geolocalización: {error}")


# =============================================================
#   ELIMINAR GEOLOCALIZACIÓN
# =============================================================
def eliminar_geolocalizacion_db():
    id_geo = input("Ingrese el ID de la geolocalización que desea eliminar: ")

    geolocalizacion = buscar_geolocalizacion_db(id_geo)
    if not geolocalizacion:
        return

    try:
        eliminar_objeto(geolocalizacion)
        print("Geolocalización eliminada correctamente.\n")

    except Exception as error:
        print(f"Error al eliminar geolocalización: {error}")       
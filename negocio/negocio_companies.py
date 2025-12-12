from datos import insertar_objeto, obtener_company_name, obtener_listado_objetos, eliminar_objeto
from modelos import Company


# =============================================================
#   BUSCAR COMPAÑÍA POR NOMBRE
# =============================================================
def buscar_compania_db_nombre(nombre):
    if nombre != '':
        compania = obtener_company_name(nombre)
        if compania is not None:
            return compania
    return None


# =============================================================
#   CREAR COMPAÑÍA EN BD
# =============================================================
def crear_compania_db(nombre, slogan, negocio):
    compania = Company(
        name=nombre,
        catchPhrase=slogan,
        bs=negocio
    )
    cia = buscar_compania_db_nombre(nombre)

    if not cia:
        try:
            id_compania = insertar_objeto(compania)
            return id_compania
        except Exception as error:
            print(f'Error al guardar la compañía: {error}')
    else:
        print('Compañía ya existe, no será agregada.')


# =============================================================
#   LISTAR COMPAÑÍAS
# =============================================================
def listar_companias_db():
    companias = obtener_listado_objetos(Company)

    if not companias:
        print("No existen compañías registradas.")
        return

    print("\n=== LISTADO DE COMPAÑÍAS ===")
    print("ID | Nombre | Slogan | Negocio")

    for c in companias:
        print(f"{c.id} | {c.name} | {c.catchPhrase} | {c.bs}")

    print("================================\n")


# =============================================================
#   MODIFICAR COMPAÑÍA
# =============================================================
def modificar_compania_db():
    nombre = input("Ingrese nombre de la compañía a modificar: ")

    compania = buscar_compania_db_nombre(nombre)
    if not compania:
        print("Compañía no encontrada.")
        return

    print("\n=== Nuevos datos de la compañía (ENTER para mantener) ===")

    nuevo_nombre = input(f"Nombre [{compania.name}]: ") or compania.name
    nuevo_slogan = input(f"Slogan [{compania.catchPhrase}]: ") or compania.catchPhrase
    nuevo_negocio = input(f"Business [{compania.bs}]: ") or compania.bs

    try:
        compania.name = nuevo_nombre
        compania.catchPhrase = nuevo_slogan
        compania.bs = nuevo_negocio

        insertar_objeto(compania, update=True)
        print("Compañía actualizada correctamente.\n")

    except Exception as error:
        print(f"Error al modificar compañía: {error}")


# =============================================================
#   ELIMINAR COMPAÑÍA
# =============================================================
def eliminar_compania_db():
    nombre = input("Ingrese el nombre de la compañía que desea eliminar: ")

    compania = buscar_compania_db_nombre(nombre)
    if not compania:
        print("Compañía no encontrada.")
        return

    try:
        eliminar_objeto(compania)
        print("Compañía eliminada correctamente.\n")

    except Exception as error:
        print(f"Error al eliminar compañía: {error}")

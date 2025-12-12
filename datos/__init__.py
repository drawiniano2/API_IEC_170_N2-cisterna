from .conexion import sesion
from .insertar_datos import insertar_objeto
from .obtener_datos import obtener_listado_objetos, obtener_user_name, obtener_company_name
from modelos import Address, Geo, Post, User, Company

def obtener_address_id(id_direccion):
    try:
        return sesion.query(Address).filter(Address.id == id_direccion).first()
    except Exception as e:
        print("Error obtener_address_id:", e)

def obtener_geo_id(id_geo):
    try:
        return sesion.query(Geo).filter(Geo.id == id_geo).first()
    except Exception as e:
        print("Error obtener_geo_id:", e)

def obtener_post_id(id_post):
    try:
        return sesion.query(Post).filter(Post.id == id_post).first()
    except Exception as e:
        print("Error obtener_post_id:", e)

def obtener_company_id(id_company):
    try:
        return sesion.query(Company).filter(Company.id == id_company).first()
    except Exception as e:
        print("Error obtener_company_id:", e)

def obtener_user_id(id_user):
    try:
        return sesion.query(User).filter(User.id == id_user).first()
    except Exception as e:
        print("Error obtener_user_id:", e)

def eliminar_objeto(obj):
    try:
        sesion.delete(obj)
        sesion.commit()
    except Exception as e:
        sesion.rollback()
        print("Error eliminar_objeto:", e)

# EXPORTAR TODO LO QUE SE NECESITA IMPORTAR DESDE AFUERA
__all__ = [
    "insertar_objeto",
    "obtener_listado_objetos",
    "obtener_user_name",
    "obtener_company_name",
    "obtener_address_id",
    "obtener_geo_id",
    "obtener_post_id",
    "obtener_company_id",
    "obtener_user_id",
    "eliminar_objeto",
    "sesion"
]

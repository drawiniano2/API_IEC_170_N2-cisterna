import requests
from prettytable import PrettyTable
from modelos import Post
from datos import insertar_objeto, obtener_post_id, obtener_listado_objetos, eliminar_objeto


# =============================================================
#   OBTENER POSTS DESDE API Y GUARDAR EN BD
# =============================================================
def obtener_posts_api(url):
    respuesta = requests.get(url)
    if respuesta.status_code == 200:
        listado_posts = respuesta.json()
        for post in listado_posts:
            crear_post_db(
                post['title'],
                post['body'],
                post['userId']
            )
    else:
        print(f"Error al obtener posts desde API: {respuesta.status_code}")


# =============================================================
#   CREAR POST EN BD
# =============================================================
def crear_post_db(titulo, contenido, id_usuario):
    publicacion = Post(
        title=titulo,
        body=contenido,
        userId=id_usuario
    )
    try:
        id_publicacion = insertar_objeto(publicacion)
        return id_publicacion
    except Exception as error:
        print(f'Error al guardar la publicación: {error}')


# =============================================================
#   LISTAR POSTS
# =============================================================
def listar_posts_db():
    posts = obtener_listado_objetos(Post)

    if not posts:
        print("No existen publicaciones registradas.")
        return

    tabla = PrettyTable()
    tabla.field_names = ["ID", "Título", "Contenido", "ID Usuario"]

    for p in posts:
        tabla.add_row([p.id, p.title, p.body, p.userId])

    print("\n=== LISTADO DE POSTS ===")
    print(tabla)
    print("=========================\n")


# =============================================================
#   BUSCAR POST POR ID
# =============================================================
def buscar_post_db(id_post):
    if id_post:
        post = obtener_post_id(id_post)
        if post:
            return post
        else:
            print("Publicación no encontrada.")
    return None


# =============================================================
#   MODIFICAR POST
# =============================================================
def modificar_post_db():
    id_post = input("Ingrese ID del post a modificar: ")

    post = buscar_post_db(id_post)
    if not post:
        return

    print("\n=== Modificar Post (ENTER para mantener valores actuales) ===")

    nuevo_titulo = input(f"Título [{post.title}]: ") or post.title
    nuevo_contenido = input(f"Contenido [{post.body}]: ") or post.body
    nuevo_userId = input(f"ID Usuario [{post.userId}]: ") or post.userId

    try:
        post.title = nuevo_titulo
        post.body = nuevo_contenido
        post.userId = nuevo_userId

        insertar_objeto(post, update=True)
        print("Post actualizado correctamente.\n")

    except Exception as error:
        print(f"Error al modificar post: {error}")


# =============================================================
#   ELIMINAR POST
# =============================================================
def eliminar_post_db():
    id_post = input("Ingrese ID del post que desea eliminar: ")

    post = buscar_post_db(id_post)
    if not post:
        return

    try:
        eliminar_objeto(post)
        print("Publicación eliminada correctamente.\n")

    except Exception as error:
        print(f"Error al eliminar publicación: {error}")

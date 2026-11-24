# Blog Django

Proyecto web de un blog desarrollado con Django. Permite gestionar publicaciones mediante operaciones CRUD (crear, listar, visualizar, editar y eliminar), utilizando el ORM de Django y una base de datos SQLite.

## Descripción

Este proyecto contiene:

- Proyecto principal `blog_project`.
- Aplicación `posts`.
- Templates HTML con herencia.
- Estilos CSS.
- Modelo `Post` para gestionar publicaciones.
- Formularios mediante `ModelForm`.
- CRUD completo de publicaciones.
- Carga y visualización de imágenes.
- Panel administrativo de Django.
- Listado dinámico de publicaciones.
- Gestión de archivos multimedia mediante Django.

## Requisitos

- Python 3.12 o superior.
- Django 6.1.3.
- Pillow.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/cgarcia9091/entrega10.git
```

Ingresar a la carpeta:

```bash
cd entrega10
```

Crear el entorno virtual:

```bash
python -m venv venv
```

Activar el entorno virtual en Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

Aplicar las migraciones:

```bash
python manage.py migrate
```

## Crear un superusuario

Para acceder al panel administrativo, ejecutar:

```bash
python manage.py createsuperuser
```

Seguir las instrucciones para crear el nombre de usuario, correo electrónico y contraseña.

## Ejecutar el servidor

```bash
python manage.py runserver
```

Abrir en el navegador:

- Inicio: http://127.0.0.1:8000/
- Publicaciones: http://127.0.0.1:8000/posts/
- Crear publicación: http://127.0.0.1:8000/posts/crear/
- Acerca de: http://127.0.0.1:8000/acerca/
- Panel administrativo: http://127.0.0.1:8000/admin/

## Modelo Post

El modelo `Post` contiene los siguientes campos:

- `titulo`: título de la publicación.
- `contenido`: contenido del post.
- `autor`: autor de la publicación.
- `fecha_creacion`: fecha generada automáticamente.
- `estado`: permite seleccionar entre borrador, publicado y archivado.
- `imagen`: permite cargar una imagen opcional para cada publicación.

## CRUD de publicaciones

La aplicación permite realizar las siguientes operaciones:

- Crear nuevas publicaciones.
- Listar todas las publicaciones.
- Visualizar el detalle de una publicación.
- Editar publicaciones existentes.
- Eliminar publicaciones mediante una confirmación.

Los formularios utilizan `ModelForm` para trabajar directamente con el modelo `Post`.

## Carga de imágenes

Se utiliza `ImageField` para permitir la carga de imágenes en las publicaciones.

La biblioteca Pillow permite procesar los archivos de imagen.

Las imágenes se almacenan en la carpeta:

```text
media/posts/
```

Configuración multimedia en `settings.py`:

```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

Durante el desarrollo, Django sirve los archivos multimedia mediante la configuración de URLs del proyecto.

La imagen es un campo opcional, por lo que se pueden crear publicaciones sin adjuntar archivos.

## ORM y publicaciones dinámicas

El proyecto utiliza el ORM de Django para consultar y administrar las publicaciones.

En la página de inicio se muestran los posts cuyo estado sea publicado, ordenados por fecha de creación descendente.

En el listado general se pueden consultar todas las publicaciones.

Las publicaciones se muestran dinámicamente en los templates `inicio.html` y `lista_posts.html`.

## Aplicaciones

- `posts`: aplicación encargada de gestionar las publicaciones del blog.

## Configuración

- Idioma: español de Argentina (`es-ar`).
- Zona horaria: `America/Argentina/Buenos_Aires`.
- Base de datos: SQLite.
- Gestión de imágenes: Pillow y Django `ImageField`.

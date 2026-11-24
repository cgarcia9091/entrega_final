# Blog Django

Proyecto web de un blog desarrollado con Django. Permite gestionar publicaciones mediante operaciones CRUD (crear, listar, visualizar, editar y eliminar), administrar usuarios y perfiles personales, utilizando el ORM de Django y una base de datos SQLite.

## Descripción

Este proyecto contiene:

- Proyecto principal `blog_project`.
- Aplicación `posts` para gestionar publicaciones.
- Aplicación `accounts` para gestionar usuarios y perfiles.
- Templates HTML con herencia.
- Estilos CSS personalizados.
- Modelo `Post` para gestionar publicaciones.
- Modelo `Perfil` relacionado con el usuario de Django.
- Formularios mediante `ModelForm` y `UserCreationForm`.
- CRUD completo de publicaciones.
- Registro e inicio de sesión de usuarios.
- Cierre de sesión.
- Visualización y edición de perfiles.
- Carga y visualización de imágenes de publicaciones y avatares.
- Protección de operaciones mediante autenticación.
- Panel administrativo de Django.
- Gestión de archivos multimedia.

## Requisitos

- Python 3.12 o superior.
- Django 6.1.3.
- Pillow.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/cgarcia9091/entrega11.git 
```

Ingresar a la carpeta:

```bash
cd entrega11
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
python manage.py makemigrations
python manage.py migrate
```

Verificar el proyecto:

```bash
python manage.py check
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
- Registro: http://127.0.0.1:8000/registro/
- Inicio de sesión: http://127.0.0.1:8000/login/
- Cierre de sesión: http://127.0.0.1:8000/logout/
- Mi perfil: http://127.0.0.1:8000/perfil/
- Editar perfil: http://127.0.0.1:8000/perfil/editar/
- Panel administrativo: http://127.0.0.1:8000/admin/

## Modelo Post

El modelo `Post` contiene los siguientes campos:

- `titulo`: título de la publicación.
- `contenido`: contenido del post.
- `autor`: autor de la publicación.
- `fecha_creacion`: fecha generada automáticamente.
- `estado`: permite seleccionar entre borrador, publicado y archivado.
- `imagen`: permite cargar una imagen opcional para cada publicación.

## Modelo Perfil

El modelo `Perfil` permite almacenar información adicional de cada usuario.

Contiene los siguientes campos:

- `usuario`: relación uno a uno con el modelo User de Django.
- `biografia`: descripción personal del usuario.
- `avatar`: imagen de perfil opcional.
- `link_web`: enlace a un sitio web personal o profesional.

Cada perfil se crea al registrar un nuevo usuario mediante la vista de registro.

## Registro y autenticación

El proyecto utiliza el sistema de autenticación integrado de Django.

Permite:

- Registrar nuevos usuarios mediante `UserCreationForm`.
- Iniciar sesión.
- Cerrar sesión.
- Redirigir a los usuarios no autenticados hacia el inicio de sesión cuando intentan acceder a páginas protegidas.
- Mostrar diferentes opciones en el menú según el estado de autenticación.

## Gestión de perfiles

Los usuarios autenticados pueden:

- Consultar su nombre de usuario y correo electrónico.
- Visualizar su biografía.
- Subir y visualizar un avatar.
- Agregar un enlace web.
- Editar su información personal.

Los formularios permiten procesar imágenes mediante `request.FILES`.

## CRUD de publicaciones

La aplicación permite realizar las siguientes operaciones:

- Crear nuevas publicaciones.
- Listar todas las publicaciones.
- Visualizar el detalle de una publicación.
- Editar publicaciones existentes.
- Eliminar publicaciones mediante una confirmación.

Los formularios utilizan `ModelForm` para trabajar directamente con el modelo `Post`.

Las operaciones de creación, edición y eliminación requieren que el usuario haya iniciado sesión.

El listado y la visualización de publicaciones permanecen disponibles para todos los visitantes.

## Carga de imágenes

Se utiliza `ImageField` para permitir la carga de imágenes en las publicaciones y los perfiles.

La biblioteca Pillow permite procesar los archivos de imagen.

Las imágenes se almacenan en las siguientes carpetas:

```text
media/
├── posts/
└── avatares/
```

Configuración multimedia en `settings.py`:

```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

Durante el desarrollo, Django sirve los archivos multimedia mediante la configuración de URLs del proyecto.

Las imágenes son opcionales tanto para las publicaciones como para los perfiles.

## ORM y publicaciones dinámicas

El proyecto utiliza el ORM de Django para consultar y administrar las publicaciones.

En la página de inicio se muestran los posts cuyo estado sea publicado, ordenados por fecha de creación descendente.

En el listado general se pueden consultar todas las publicaciones.

Las publicaciones se muestran dinámicamente en los templates `inicio.html` y `lista_posts.html`.

## Aplicaciones

- `posts`: aplicación encargada de gestionar las publicaciones del blog.
- `accounts`: aplicación encargada del registro, autenticación y gestión de perfiles de usuario.

## Configuración

- Idioma: español de Argentina (`es-ar`).
- Zona horaria: `America/Argentina/Buenos_Aires`.
- Base de datos: SQLite.
- Gestión de imágenes: Pillow y Django `ImageField`.
- Autenticación: sistema integrado de Django.
- Entorno virtual: `venv`.


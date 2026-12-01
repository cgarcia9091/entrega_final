# Blog Django - Entrega Final

Proyecto web de un blog desarrollado con **Python y Django**, que permite gestionar publicaciones, registrar usuarios, administrar perfiles personales y cargar imágenes.

El proyecto integra las funcionalidades desarrolladas durante el curso, aplicando programación orientada a objetos, modelos, formularios, vistas, templates, autenticación y operaciones CRUD mediante el ORM de Django.

## Tecnologías utilizadas

- Python 3.12 o superior.
- Django 6.1.3.
- SQLite.
- Pillow.
- HTML5.
- CSS3.
- Git y GitHub.

## Estructura del proyecto

El proyecto está organizado en las siguientes aplicaciones:

- `blog_project`: configuración principal del proyecto Django.
- `posts`: gestión de publicaciones del blog.
- `accounts`: registro, autenticación y gestión de perfiles de usuario.

También incluye templates HTML, archivos estáticos CSS, migraciones y archivos de configuración.

## Funcionalidades principales

### Gestión de publicaciones

- Crear publicaciones.
- Consultar el listado de publicaciones.
- Visualizar el detalle de cada publicación.
- Editar publicaciones propias.
- Eliminar publicaciones propias.
- Asignación automática del autor según el usuario autenticado.
- Selección de estado: borrador, publicado o archivado.
- Carga opcional de imágenes.

Los visitantes pueden consultar las publicaciones. Para crear, editar o eliminar se requiere iniciar sesión. Cada usuario solamente puede modificar o eliminar sus propias publicaciones.

### Usuarios y autenticación

- Registro de nuevos usuarios.
- Inicio de sesión.
- Cierre de sesión.
- Protección de vistas mediante autenticación.
- Navegación adaptada al estado de sesión.

### Perfiles de usuario

Cada usuario dispone de un perfil relacionado mediante una relación uno a uno (`OneToOneField`) con el modelo de usuario de Django.

Permite:

- Consultar información personal.
- Editar la biografía.
- Cargar y visualizar un avatar.
- Agregar un enlace web personal o profesional.

Los perfiles se crean automáticamente al registrar un usuario.

### Imágenes y archivos multimedia

Se utiliza `ImageField` junto con la biblioteca Pillow para gestionar imágenes de publicaciones y avatares.

Configuración multimedia:

```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

Los archivos se almacenan localmente dentro de la carpeta `media/`, organizada en subcarpetas para publicaciones y avatares.

## Requisitos

- Python 3.12 o superior.
- Git.
- pip.

Las dependencias del proyecto se encuentran en `requirements.txt`.

## Instalación y configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/cgarcia9091/entrega_final.git
```

Ingresar a la carpeta:

```bash
cd entrega_final
```

### 2. Crear y activar el entorno virtual

Crear el entorno:

```bash
python -m venv venv
```

Activarlo en Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 4. Configurar las variables de entorno

El proyecto utiliza variables de entorno para configurar la clave secreta, el modo de depuración y los hosts permitidos.

Se incluye el archivo `.env.example` como plantilla de referencia. Django no carga automáticamente ese archivo; las variables deben definirse en el entorno.

En Windows PowerShell se pueden definir las variables para la sesión actual:

```powershell
$env:DJANGO_SECRET_KEY = "colocar-una-clave-secreta-propia"
$env:DJANGO_DEBUG = "True"
$env:DJANGO_ALLOWED_HOSTS = "localhost,127.0.0.1"
```

Para generar una clave secreta nueva:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

La clave generada debe configurarse como valor de `DJANGO_SECRET_KEY`. No se debe publicar ni subir al repositorio.

Para un entorno de producción se debe utilizar una clave secreta propia, desactivar el modo DEBUG y configurar los hosts permitidos.

### 5. Aplicar las migraciones

```bash
python manage.py migrate
```

### 6. Crear un superusuario

```bash
python manage.py createsuperuser
```

Este usuario permitirá acceder al panel de administración de Django.

### 7. Ejecutar el servidor

```bash
python manage.py runserver
```

Abrir en el navegador:

`http://127.0.0.1:8000/`

## Panel de administración

El panel de administración se encuentra en:

`http://127.0.0.1:8000/admin/`

Ingresar con las credenciales del superusuario creado anteriormente.

## Pruebas automatizadas

El proyecto incluye pruebas para verificar funcionalidades de publicaciones, permisos de edición y eliminación, registro, inicio de sesión y acceso a perfiles.

Para ejecutarlas:

```bash
python manage.py test
```

## Archivos excluidos del repositorio

Por razones de seguridad y mantenimiento, el repositorio no incluye:

- `venv/`: entorno virtual local.
- `db.sqlite3`: base de datos local.
- `media/`: imágenes y archivos multimedia cargados por los usuarios.
- `.env`: variables de entorno privadas.
- `__pycache__/` y archivos `.pyc`.

Al clonar el proyecto se deben aplicar las migraciones y crear un superusuario. Las imágenes deberán cargarse nuevamente si no se dispone de una copia de la carpeta multimedia.

## Autor

Proyecto desarrollado como entrega final del curso de Python y Django.
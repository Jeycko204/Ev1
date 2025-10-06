# Secreto Heladería - Aplicación Django

## Descripción

Secreto Heladería es una aplicación web desarrollada con Django que permite mostrar un catálogo completo de productos de heladería, incluyendo helados artesanales, pastelería, bebidas y más.

## Características

- **Catálogo de 3 niveles**: Categorías principales, subcategorías y productos individuales
- **Navegación completa**: Desde el catálogo principal hasta el detalle de cada producto
- **Información de la empresa**: Historia, misión, visión, valores y contacto
- **Panel de administración**: Gestión completa de productos y categorías
- **Diseño responsive**: Interfaz moderna con Bootstrap 5
- **Idioma español**: Configurado para Chile con zona horaria local

## Requisitos

- Python 3.8+
- Django 5.1+
- SQLite3 (incluido con Python)

## Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   cd /ruta/destino
   # Copiar los archivos del proyecto
   ```

2. **Instalar dependencias**
   ```bash
   pip install django
   ```

3. **Configurar la base de datos**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Crear superusuario**
   ```bash
   python manage.py createsuperuser
   ```

5. **Poblar con datos de ejemplo**
   ```bash
   python manage.py populate_data
   ```

6. **Iniciar el servidor**
   ```bash
   python manage.py runserver
   ```

## Estructura del Proyecto

```
Secretoheladeria01/
├── catalogo/                 # Aplicación principal
│   ├── models.py            # Modelos de datos
│   ├── views.py             # Vistas de la aplicación
│   ├── urls.py              # URLs de la aplicación
│   ├── admin.py             # Configuración del admin
│   └── management/          # Comandos personalizados
├── templates/               # Plantillas HTML
│   ├── base.html           # Plantilla base
│   └── catalogo/           # Plantillas específicas
├── static/                  # Archivos estáticos
│   ├── css/                # Estilos CSS
│   ├── js/                 # JavaScript
│   └── images/             # Imágenes
├── media/                   # Archivos subidos por usuarios
├── manage.py               # Script de gestión de Django
├── settings.py             # Configuración del proyecto
└── urls.py                 # URLs principales
```

## Modelos de Datos

### Categoria
- Nombre y descripción
- Imagen opcional
- Orden de visualización

### Subcategoria
- Relacionada con una categoría
- Nombre y descripción
- Imagen opcional

### Producto
- Nombre, descripción e ingredientes
- Tiempo de preparación/conservación
- Precio y disponibilidad
- Imagen del producto
- Marcado como destacado

### InformacionEmpresa
- Historia, misión, visión y valores
- Información de contacto
- Enlaces a redes sociales

## Navegación

1. **Página de Inicio** (`/`)
   - Catálogo de categorías principales
   - Productos destacados
   - Información general de la empresa

2. **Categoría** (`/categoria/<id>/`)
   - Muestra subcategorías de una categoría específica

3. **Subcategoría** (`/subcategoria/<id>/`)
   - Lista de productos de una subcategoría

4. **Producto** (`/producto/<id>/`)
   - Detalle completo del producto
   - Información de ingredientes y tiempos

5. **Sobre Nosotros** (`/sobre-nosotros/`)
   - Historia, misión, visión y valores

6. **Contacto** (`/contacto/`)
   - Información de contacto y ubicación

## Panel de Administración

Accede a `/admin/` con las credenciales del superusuario para:

- Gestionar categorías y subcategorías
- Agregar/editar productos
- Configurar información de la empresa
- Administrar usuarios y permisos

## Personalización

### Agregar Nuevos Productos

1. Acceder al panel de administración
2. Ir a "Productos" → "Agregar producto"
3. Completar la información requerida
4. Asignar a una subcategoría existente

### Modificar Categorías

1. En el admin, ir a "Categorías"
2. Editar o crear nuevas categorías
3. Ajustar el orden de visualización

### Cambiar Información de la Empresa

1. En el admin, ir a "Información de la Empresa"
2. Editar los campos según sea necesario
3. Guardar los cambios

## Tecnologías Utilizadas

- **Backend**: Django 5.1+
- **Base de Datos**: SQLite3
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Iconos**: Font Awesome 6
- **Responsive Design**: Mobile-first approach

## Configuración de Producción

Para entornos de producción, considerar:

1. **Base de datos**: Cambiar a PostgreSQL o MySQL
2. **Archivos estáticos**: Configurar CDN o servidor web
3. **Seguridad**: Configurar DEBUG=False y ALLOWED_HOSTS
4. **HTTPS**: Configurar certificados SSL
5. **Backup**: Implementar sistema de respaldo de base de datos

## Soporte

Para soporte técnico o consultas:
- Email: info@secretoheladeria.cl
- Documentación Django: https://docs.djangoproject.com/

## Licencia

Este proyecto es desarrollado para fines educativos y comerciales de Secreto Heladería.

---

**Desarrollado con ❤️ para Secreto Heladería**

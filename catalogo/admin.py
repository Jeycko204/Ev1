from django.contrib import admin
from .models import Categoria, Subcategoria, Producto, InformacionEmpresa

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'orden', 'descripcion']
    list_editable = ['orden']
    search_fields = ['nombre']
    ordering = ['orden']

@admin.register(Subcategoria)
class SubcategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'categoria', 'orden']
    list_editable = ['orden']
    list_filter = ['categoria']
    search_fields = ['nombre', 'categoria__nombre']
    ordering = ['categoria', 'orden']

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'subcategoria', 'precio', 'disponible', 'destacado', 'orden']
    list_editable = ['precio', 'disponible', 'destacado', 'orden']
    list_filter = ['subcategoria__categoria', 'subcategoria', 'disponible', 'destacado']
    search_fields = ['nombre', 'descripcion', 'ingredientes']
    ordering = ['subcategoria', 'orden']
    readonly_fields = ['fecha_creacion']

@admin.register(InformacionEmpresa)
class InformacionEmpresaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'telefono', 'email']
    fieldsets = (
        ('Información General', {
            'fields': ('titulo', 'historia', 'mision', 'vision', 'valores')
        }),
        ('Contacto', {
            'fields': ('direccion', 'telefono', 'email', 'horario_atencion')
        }),
        ('Redes Sociales', {
            'fields': ('facebook', 'instagram', 'twitter'),
            'classes': ('collapse',)
        }),
    )

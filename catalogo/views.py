from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from .models import Categoria, Subcategoria, Producto, InformacionEmpresa

def inicio(request):
    """Vista para la página principal"""
    categorias = Categoria.objects.all()
    productos_destacados = Producto.objects.filter(destacado=True, disponible=True)[:6]
    info_empresa = InformacionEmpresa.objects.first()
    
    context = {
        'categorias': categorias,
        'productos_destacados': productos_destacados,
        'info_empresa': info_empresa,
    }
    return render(request, 'catalogo/inicio.html', context)

def categoria_detail(request, categoria_id):
    """Vista para mostrar una categoría específica y sus subcategorías"""
    categoria = get_object_or_404(Categoria, id=categoria_id)
    subcategorias = categoria.subcategorias.all()
    
    context = {
        'categoria': categoria,
        'subcategorias': subcategorias,
    }
    return render(request, 'catalogo/categoria_detail.html', context)

def subcategoria_detail(request, subcategoria_id):
    """Vista para mostrar una subcategoría específica y sus productos"""
    subcategoria = get_object_or_404(Subcategoria, id=subcategoria_id)
    productos = subcategoria.productos.filter(disponible=True)
    
    context = {
        'subcategoria': subcategoria,
        'productos': productos,
    }
    return render(request, 'catalogo/subcategoria_detail.html', context)

def producto_detail(request, producto_id):
    """Vista para mostrar el detalle de un producto específico"""
    producto = get_object_or_404(Producto, id=producto_id, disponible=True)
    
    context = {
        'producto': producto,
    }
    return render(request, 'catalogo/producto_detail.html', context)

def sobre_nosotros(request):
    """Vista para mostrar información de la empresa"""
    info_empresa = InformacionEmpresa.objects.first()
    
    context = {
        'info_empresa': info_empresa,
    }
    return render(request, 'catalogo/sobre_nosotros.html', context)

def contacto(request):
    """Vista para mostrar información de contacto"""
    info_empresa = InformacionEmpresa.objects.first()
    
    context = {
        'info_empresa': info_empresa,
    }
    return render(request, 'catalogo/contacto.html', context)

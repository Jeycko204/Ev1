from django.urls import path
from . import views

app_name = 'catalogo'

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('categoria/<int:categoria_id>/', views.categoria_detail, name='categoria_detail'),
    path('subcategoria/<int:subcategoria_id>/', views.subcategoria_detail, name='subcategoria_detail'),
    path('producto/<int:producto_id>/', views.producto_detail, name='producto_detail'),
    path('sobre-nosotros/', views.sobre_nosotros, name='sobre_nosotros'),
    path('contacto/', views.contacto, name='contacto'),
]

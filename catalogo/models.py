from django.db import models

class Categoria(models.Model):
    """Modelo para las categorías principales del catálogo"""
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='categorias/', blank=True, null=True)
    orden = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['orden']
        verbose_name_plural = "Categorías"
    
    def __str__(self):
        return self.nombre
    
    def get_imagen_display(self):
        """
        Obtiene la imagen de la categoría o la imagen del primer producto disponible
        """
        # Si la categoría tiene imagen propia, la devuelve
        if self.imagen:
            return self.imagen
        
        # Busca el primer producto con imagen en todas las subcategorías
        for subcategoria in self.subcategorias.all():
            primer_producto = subcategoria.productos.filter(imagen__isnull=False).first()
            if primer_producto:
                return primer_producto.imagen
        
        # Si no encuentra ninguna imagen, devuelve None
        return None

class Subcategoria(models.Model):
    """Modelo para las subcategorías de productos"""
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='subcategorias')
    imagen = models.ImageField(upload_to='subcategorias/', blank=True, null=True)
    orden = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['orden']
        verbose_name_plural = "Subcategorías"
    
    def __str__(self):
        return f"{self.categoria.nombre} - {self.nombre}"
    
    def get_imagen_display(self):
        """
        Obtiene la imagen de la subcategoría o la imagen del primer producto disponible
        """
        # Si la subcategoría tiene imagen propia, la devuelve
        if self.imagen:
            return self.imagen
        
        # Busca el primer producto con imagen en esta subcategoría
        primer_producto = self.productos.filter(imagen__isnull=False).first()
        if primer_producto:
            return primer_producto.imagen
        
        # Si no encuentra ninguna imagen, devuelve None
        return None

class Producto(models.Model):
    """Modelo para los productos individuales"""
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    ingredientes = models.TextField()
    tiempo_preparacion = models.CharField(max_length=100, blank=True)
    tiempo_conservacion = models.CharField(max_length=100, blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    subcategoria = models.ForeignKey(Subcategoria, on_delete=models.CASCADE, related_name='productos')
    disponible = models.BooleanField(default=True)
    destacado = models.BooleanField(default=False)
    orden = models.IntegerField(default=0)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['orden', 'nombre']
        verbose_name_plural = "Productos"
    
    def __str__(self):
        return self.nombre

class InformacionEmpresa(models.Model):
    """Modelo para la información general de la empresa"""
    titulo = models.CharField(max_length=200)
    historia = models.TextField()
    mision = models.TextField()
    vision = models.TextField()
    valores = models.TextField()
    direccion = models.TextField()
    telefono = models.CharField(max_length=20)
    email = models.EmailField()
    horario_atencion = models.TextField()
    facebook = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    
    class Meta:
        verbose_name_plural = "Información de la Empresa"
    
    def __str__(self):
        return self.titulo

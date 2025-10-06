from django.core.management.base import BaseCommand
from django.utils import timezone
from catalogo.models import Categoria, Subcategoria, Producto, InformacionEmpresa


class Command(BaseCommand):
    help = 'Pobla la base de datos con datos de ejemplo para Secreto Heladería'

    def handle(self, *args, **options):
        self.stdout.write('Iniciando población de datos...')

        # Crear información de la empresa
        info_empresa, created = InformacionEmpresa.objects.get_or_create(
            titulo="Secreto Heladería",
            defaults={
                'historia': 'Secreto Heladería nació en 2010 con la pasión de crear los mejores helados artesanales de Chile. Comenzamos como una pequeña heladería familiar en Santiago y hoy somos reconocidos por nuestra calidad y sabor único.',
                'mision': 'Ofrecer a nuestros clientes los helados artesanales más deliciosos y frescos, elaborados con ingredientes naturales de la más alta calidad, creando momentos de felicidad y satisfacción.',
                'vision': 'Ser la heladería artesanal líder en Chile, reconocida por la excelencia en el sabor, la innovación en productos y el compromiso con la calidad artesanal.',
                'valores': 'Calidad artesanal, frescura, innovación, pasión por el sabor, compromiso con el cliente, sostenibilidad y tradición familiar.',
                'direccion': 'Av. Providencia 1234, Providencia, Santiago, Chile',
                'telefono': '+56 2 2345 6789',
                'email': 'info@secretoheladeria.cl',
                'horario_atencion': 'Lunes a Domingo: 10:00 - 22:00',
                'facebook': 'https://facebook.com/secretoheladeria',
                'instagram': 'https://instagram.com/secretoheladeria',
                'twitter': 'https://twitter.com/secretoheladeria'
            }
        )
        
        if created:
            self.stdout.write(self.style.SUCCESS('✓ Información de empresa creada'))
        else:
            self.stdout.write('✓ Información de empresa ya existe')

        # Crear categorías principales
        categorias_data = [
            {
                'nombre': 'Helados Artesanales',
                'descripcion': 'Nuestros helados artesanales están elaborados con leche fresca y frutas naturales, sin conservantes artificiales.',
                'orden': 1
            },
            {
                'nombre': 'Pastelería de Vitrina',
                'descripcion': 'Deliciosos pasteles, tortas y postres elaborados diariamente con ingredientes frescos y de la mejor calidad.',
                'orden': 2
            },
            {
                'nombre': 'Café, Té y Bebidas',
                'descripcion': 'Bebidas calientes y frías preparadas con granos de café premium y tés seleccionados.',
                'orden': 3
            },
            {
                'nombre': 'Jugos Naturales',
                'descripcion': 'Jugos frescos elaborados con frutas de temporada, sin azúcares añadidos.',
                'orden': 4
            },
            {
                'nombre': 'Promociones y Combos',
                'descripcion': 'Ofertas especiales y combinaciones perfectas para disfrutar en familia o con amigos.',
                'orden': 5
            }
        ]

        for cat_data in categorias_data:
            categoria, created = Categoria.objects.get_or_create(
                nombre=cat_data['nombre'],
                defaults=cat_data
            )
            if created:
                self.stdout.write(f'✓ Categoría "{categoria.nombre}" creada')

        # Crear subcategorías
        subcategorias_data = [
            # Helados Artesanales
            {
                'categoria_nombre': 'Helados Artesanales',
                'nombre': 'Helados de Frutas',
                'descripcion': 'Helados naturales elaborados con frutas frescas de temporada.',
                'orden': 1
            },
            {
                'categoria_nombre': 'Helados Artesanales',
                'nombre': 'Helados de Crema',
                'descripcion': 'Helados cremosos con sabores clásicos y especiales.',
                'orden': 2
            },
            {
                'categoria_nombre': 'Helados Artesanales',
                'nombre': 'Helados de Chocolate',
                'descripcion': 'Para los amantes del chocolate, con diferentes intensidades y texturas.',
                'orden': 3
            },
            {
                'categoria_nombre': 'Helados Artesanales',
                'nombre': 'Helados Veganos',
                'descripcion': 'Helados elaborados con leches vegetales y sin ingredientes de origen animal.',
                'orden': 4
            },
            {
                'categoria_nombre': 'Helados Artesanales',
                'nombre': 'Helados Sin Azúcar',
                'descripcion': 'Helados especiales para diabéticos, endulzados con stevia natural.',
                'orden': 5
            },
            
            # Pastelería de Vitrina
            {
                'categoria_nombre': 'Pastelería de Vitrina',
                'nombre': 'Tortas Clásicas',
                'descripcion': 'Tortas tradicionales con recetas de la abuela.',
                'orden': 1
            },
            {
                'categoria_nombre': 'Pastelería de Vitrina',
                'nombre': 'Pasteles Especiales',
                'descripcion': 'Pasteles únicos con sabores innovadores y presentaciones especiales.',
                'orden': 2
            },
            {
                'categoria_nombre': 'Pastelería de Vitrina',
                'nombre': 'Postres Individuales',
                'descripcion': 'Postres perfectos para una persona, ideales para regalo o consumo individual.',
                'orden': 3
            },
            {
                'categoria_nombre': 'Pastelería de Vitrina',
                'nombre': 'Galletas y Dulces',
                'descripcion': 'Galletas artesanales y dulces tradicionales chilenos.',
                'orden': 4
            },
            {
                'categoria_nombre': 'Pastelería de Vitrina',
                'nombre': 'Tortas a Pedido',
                'descripcion': 'Tortas personalizadas para eventos especiales y celebraciones.',
                'orden': 5
            },
            
            # Café, Té y Bebidas
            {
                'categoria_nombre': 'Café, Té y Bebidas',
                'nombre': 'Café Espresso',
                'descripcion': 'Café de grano premium preparado en máquina profesional.',
                'orden': 1
            },
            {
                'categoria_nombre': 'Café, Té y Bebidas',
                'nombre': 'Café con Leche',
                'descripcion': 'Café combinado con leche fresca en diferentes proporciones.',
                'orden': 2
            },
            {
                'categoria_nombre': 'Café, Té y Bebidas',
                'nombre': 'Tés e Infusiones',
                'descripcion': 'Variedad de tés e infusiones herbales para todos los gustos.',
                'orden': 3
            },
            {
                'categoria_nombre': 'Café, Té y Bebidas',
                'nombre': 'Bebidas Frías',
                'descripcion': 'Bebidas refrescantes perfectas para el verano.',
                'orden': 4
            },
            {
                'categoria_nombre': 'Café, Té y Bebidas',
                'nombre': 'Bebidas Calientes',
                'descripcion': 'Bebidas reconfortantes para los días fríos.',
                'orden': 5
            },
            
            # Jugos Naturales
            {
                'categoria_nombre': 'Jugos Naturales',
                'nombre': 'Jugos de Frutas',
                'descripcion': 'Jugos 100% naturales elaborados con frutas frescas.',
                'orden': 1
            },
            {
                'categoria_nombre': 'Jugos Naturales',
                'nombre': 'Batidos de Frutas',
                'descripcion': 'Batidos cremosos con frutas y leche o yogurt.',
                'orden': 2
            },
            {
                'categoria_nombre': 'Jugos Naturales',
                'nombre': 'Jugos Verdes',
                'descripcion': 'Jugos saludables con vegetales y frutas.',
                'orden': 3
            },
            {
                'categoria_nombre': 'Jugos Naturales',
                'nombre': 'Jugos Detox',
                'descripcion': 'Jugos depurativos para limpiar el organismo.',
                'orden': 4
            },
            {
                'categoria_nombre': 'Jugos Naturales',
                'nombre': 'Jugos Energéticos',
                'descripcion': 'Jugos revitalizantes con ingredientes energéticos.',
                'orden': 5
            },
            
            # Promociones y Combos
            {
                'categoria_nombre': 'Promociones y Combos',
                'nombre': 'Combos Familiares',
                'descripcion': 'Ofertas especiales para disfrutar en familia.',
                'orden': 1
            },
            {
                'categoria_nombre': 'Promociones y Combos',
                'nombre': 'Combos de Pareja',
                'descripcion': 'Combinaciones románticas para dos personas.',
                'orden': 2
            },
            {
                'categoria_nombre': 'Promociones y Combos',
                'nombre': 'Ofertas de Temporada',
                'descripcion': 'Promociones especiales según la época del año.',
                'orden': 3
            },
            {
                'categoria_nombre': 'Promociones y Combos',
                'nombre': 'Descuentos por Volumen',
                'descripcion': 'Descuentos especiales para pedidos grandes.',
                'orden': 4
            },
            {
                'categoria_nombre': 'Promociones y Combos',
                'nombre': 'Combos de Cumpleaños',
                'descripcion': 'Paquetes especiales para celebrar cumpleaños.',
                'orden': 5
            }
        ]

        for subcat_data in subcategorias_data:
            categoria = Categoria.objects.get(nombre=subcat_data['categoria_nombre'])
            subcategoria, created = Subcategoria.objects.get_or_create(
                nombre=subcat_data['nombre'],
                categoria=categoria,
                defaults={
                    'descripcion': subcat_data['descripcion'],
                    'orden': subcat_data['orden']
                }
            )
            if created:
                self.stdout.write(f'✓ Subcategoría "{subcategoria.nombre}" creada')

        # Crear productos de ejemplo
        productos_data = [
            # Helados de Frutas
            {
                'subcategoria_nombre': 'Helados de Frutas',
                'nombre': 'Yogurt con Papaya',
                'descripcion': 'Helado cremoso de yogurt natural con trozos de papaya fresca.',
                'ingredientes': 'Yogurt natural, papaya fresca, azúcar orgánica, vainilla natural',
                'tiempo_conservacion': '3 meses en congelador',
                'precio': 2500,
                'destacado': True,
                'orden': 1
            },
            {
                'subcategoria_nombre': 'Helados de Frutas',
                'nombre': 'Limón Menta',
                'descripcion': 'Refrescante helado de limón con un toque de menta fresca.',
                'ingredientes': 'Jugo de limón natural, menta fresca, azúcar, crema de leche',
                'tiempo_conservacion': '3 meses en congelador',
                'precio': 2300,
                'destacado': False,
                'orden': 2
            },
            {
                'subcategoria_nombre': 'Helados de Frutas',
                'nombre': 'Frutilla Natural',
                'descripcion': 'Helado de frutilla elaborado con frutas frescas de la temporada.',
                'ingredientes': 'Frutillas frescas, azúcar, crema de leche, vainilla',
                'tiempo_conservacion': '3 meses en congelador',
                'precio': 2400,
                'destacado': True,
                'orden': 3
            },
            {
                'subcategoria_nombre': 'Helados de Frutas',
                'nombre': 'Chocolate Amargo',
                'descripcion': 'Helado de chocolate amargo con 70% de cacao premium.',
                'ingredientes': 'Chocolate amargo 70%, crema de leche, azúcar, vainilla',
                'tiempo_conservacion': '3 meses en congelador',
                'precio': 2800,
                'destacado': True,
                'orden': 4
            },
            {
                'subcategoria_nombre': 'Helados de Frutas',
                'nombre': 'Vainilla Artesanal',
                'descripcion': 'Helado de vainilla clásico elaborado con vainas de vainilla natural.',
                'ingredientes': 'Vainas de vainilla, crema de leche, azúcar, yemas de huevo',
                'tiempo_conservacion': '3 meses en congelador',
                'precio': 2200,
                'destacado': False,
                'orden': 5
            },
            
            # Pasteles Especiales
            {
                'subcategoria_nombre': 'Pasteles Especiales',
                'nombre': 'Torta de Hojarasca',
                'descripcion': 'Torta tradicional chilena con capas de hojarasca y manjar.',
                'ingredientes': 'Harina, mantequilla, manjar, azúcar glass, huevos',
                'tiempo_preparacion': '2 horas',
                'precio': 15000,
                'destacado': True,
                'orden': 1
            },
            {
                'subcategoria_nombre': 'Pasteles Especiales',
                'nombre': 'Pie de Limón',
                'descripcion': 'Pie de limón con merengue italiano y base de galletas.',
                'ingredientes': 'Galletas, mantequilla, limones, azúcar, huevos, crema',
                'tiempo_preparacion': '1.5 horas',
                'precio': 8000,
                'destacado': False,
                'orden': 2
            },
            {
                'subcategoria_nombre': 'Pasteles Especiales',
                'nombre': 'Brownies',
                'descripcion': 'Brownies de chocolate con nueces y chips de chocolate.',
                'ingredientes': 'Chocolate negro, mantequilla, huevos, azúcar, harina, nueces',
                'tiempo_preparacion': '45 minutos',
                'precio': 3500,
                'destacado': True,
                'orden': 3
            },
            {
                'subcategoria_nombre': 'Pasteles Especiales',
                'nombre': 'Queques',
                'descripcion': 'Queques caseros con diferentes sabores y rellenos.',
                'ingredientes': 'Harina, azúcar, huevos, mantequilla, leche, vainilla',
                'tiempo_preparacion': '1 hora',
                'precio': 4000,
                'destacado': False,
                'orden': 4
            },
            {
                'subcategoria_nombre': 'Pasteles Especiales',
                'nombre': 'Tortas a Pedido',
                'descripcion': 'Tortas personalizadas para eventos especiales.',
                'ingredientes': 'Ingredientes premium según el diseño y sabor solicitado',
                'tiempo_preparacion': '3-5 días',
                'precio': 25000,
                'destacado': True,
                'orden': 5
            }
        ]

        for prod_data in productos_data:
            subcategoria = Subcategoria.objects.get(nombre=prod_data['subcategoria_nombre'])
            producto, created = Producto.objects.get_or_create(
                nombre=prod_data['nombre'],
                subcategoria=subcategoria,
                defaults={
                    'descripcion': prod_data['descripcion'],
                    'ingredientes': prod_data['ingredientes'],
                    'tiempo_preparacion': prod_data.get('tiempo_preparacion', ''),
                    'tiempo_conservacion': prod_data.get('tiempo_conservacion', ''),
                    'precio': prod_data['precio'],
                    'destacado': prod_data['destacado'],
                    'orden': prod_data['orden']
                }
            )
            if created:
                self.stdout.write(f'✓ Producto "{producto.nombre}" creado')

        self.stdout.write(self.style.SUCCESS('¡Datos poblados exitosamente!'))
        self.stdout.write('Puedes acceder al admin con:')
        self.stdout.write('Usuario: admin')
        self.stdout.write('Contraseña: (la que configuraste)')
        self.stdout.write('URL: /admin/')

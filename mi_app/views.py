from django.shortcuts import render
from .models import producto

def lista_productos(request):
    filtro = request.GET.get('disponibilidad')

    if filtro == 'disponibles':
        productos = producto.objects.filter(disponible=True)
        titulo = "Productos Disponibles"
    elif filtro == 'agotados':
        productos = producto.objects.filter(disponible=False)
        titulo = "Productos Agotados"
    else:
        productos = producto.objects.all()
        titulo = "Todos los Productos"

    return render(request, 'productos.html', {
        'productos': productos,
        'titulo': titulo
    })

# Create your views here.

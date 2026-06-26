from django.shortcuts import render, redirect, get_object_or_404
from .models import Actividad

# 1. Consultar (Read)
def listar_actividades(request):
    actividades = Actividad.objects.all()
    return render(request, 'agenda/listar.html', {'actividades': actividades})

# 2. Crear (Create)
def crear_actividad(request):
    if request.method == 'POST':
        titulo = request.POST['titulo']
        descripcion = request.POST['descripcion']
        fecha = request.POST['fecha']
        Actividad.objects.create(titulo=titulo, descripcion=descripcion, fecha=fecha)
        return redirect('listar_actividades')
    return render(request, 'agenda/crear.html')

# 3. Modificar (Update)
def modificar_actividad(request, id):
    actividad = get_object_or_404(Actividad, id=id)
    if request.method == 'POST':
        actividad.titulo = request.POST['titulo']
        actividad.descripcion = request.POST['descripcion']
        actividad.fecha = request.POST['fecha']
        actividad.save()
        return redirect('listar_actividades')
    return render(request, 'agenda/modificar.html', {'actividad': actividad})

# 4. Eliminar (Delete)
def eliminar_actividad(request, id):
    actividad = get_object_or_404(Actividad, id=id)
    if request.method == 'POST':
        actividad.delete()
        return redirect('listar_actividades')
    return render(request, 'agenda/eliminar.html', {'actividad': actividad})
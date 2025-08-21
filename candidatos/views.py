from django.shortcuts import render
from .models import Tarea

def lista_tareas(request):
    # Esta línea busca TODAS las tareas en la base de datos.
    tareas = Tarea.objects.all() 

    # Esta línea renderiza el archivo HTML 'lista_tareas.html'
    # y le pasa la lista de tareas para que pueda usarlas.
    return render(request, 'candidatos/lista_tareas.html', {'tareas': tareas})
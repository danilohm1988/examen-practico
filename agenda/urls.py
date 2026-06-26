from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_actividades, name='listar_actividades'),
    path('crear/', views.crear_actividad, name='crear_actividad'),
    path('modificar/<int:id>/', views.modificar_actividad, name='modificar_actividad'),
    path('eliminar/<int:id>/', views.eliminar_actividad, name='eliminar_actividad'),
]
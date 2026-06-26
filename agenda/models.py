from django.db import models

class Actividad(models.Model):
    titulo = models.CharField(max_length=150)
    descripcion = models.TextField()
    fecha = models.DateField()

    def __str__(self):
        return self.titulo
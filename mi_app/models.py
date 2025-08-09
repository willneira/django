from django.db import models

disponible = models.BooleanField(default=True)

# Create your models here.
class Estudiante(models.Model):
    nombre = models.CharField(max_length=100)
    edad = models.IntegerField()

    def _str_(self):
        return self.nombre
    
class producto(models.Model): 
    nombre = models.CharField(max_length=100)  
    precio = models.FloatField()
    disponible = models.BooleanField(default=True)

    def _str_(self):
        return self.precio


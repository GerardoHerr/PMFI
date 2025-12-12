#-*- coding: utf-8 -*-

from django.db import models

class Plantacion(models.Model):
    class Meta:
        pass

    nombre = models.CharField()
    fechaRegistro = models.DateField()
    espacio = models.FloatField()


    def generarAlerta(self, ):
        pass

    def ExcedeValorHumbral(self, cultivo, DatoSensor):
        pass


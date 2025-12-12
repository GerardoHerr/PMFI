#-*- coding: utf-8 -*-

from django.db import models

class Sensor(models.Model):
    class Meta:
        pass

    tipoSensor = models.CharField()
    estado = models.CharField()
    ubicacion = models.CharField()



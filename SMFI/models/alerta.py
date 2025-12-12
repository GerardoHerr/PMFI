#-*- coding: utf-8 -*-

from django.db import models

class Alerta(models.Model):
    class Meta:
        pass

    tipoAlerta = models.CharField()
    descripcion = models.CharField()
    fechaGeneracion = models.DateField()
    estado = models.CharField()



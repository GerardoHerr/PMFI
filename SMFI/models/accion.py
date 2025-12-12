#-*- coding: utf-8 -*-

from django.db import models

class Accion(models.Model):
    class Meta:
        pass

    tipoAccion = models.CharField()
    fechaEjecucion = models.DateField()

    def ejecutarAccion(self, ):
        pass


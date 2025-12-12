#-*- coding: utf-8 -*-

from django.db import models

class DatoSensor(models.Model):
    class Meta:
        pass

    valor = models.CharField()
    fechaRegistro = models.DateField()
    horaRegistro = models.TimeField()


    def ObtenerValor(self, ):
        pass


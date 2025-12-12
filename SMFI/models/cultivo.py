#-*- coding: utf-8 -*-

from django.db import models

class Cultivo(models.Model):
    class Meta:
        pass

    nombreCultivo = models.CharField()
    tipoCultivo = models.CharField()
    familia = models.CharField()
    semilla = models.CharField()



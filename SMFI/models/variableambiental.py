#-*- coding: utf-8 -*-

from django.db import models

class VariableAmbiental(models.Model):
    class Meta:
        pass

    nombre = models.CharField()
    unidad = models.CharField()



#-*- coding: utf-8 -*-

from django.db import models

class ConfiguracionUmbral(models.Model):
    class Meta:
        pass

    valorMinimo = models.FloatField()
    valorMaximo = models.FloatField()
    fechaConfiguracion = models.DateField()



#-*- coding: utf-8 -*-

from django.db import models

class ConfiguracionTomaDecision(models.Model):
    class Meta:
        pass

    tipoConfiguracion = models.CharField()
    criterioDecision = models.CharField()
    fechaConfiguracion = models.DateField()



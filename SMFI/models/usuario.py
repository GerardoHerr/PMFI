#-*- coding: utf-8 -*-

from django.db import models

class Usuario(models.Model):
    class Meta:
        pass

    nombre = models.CharField()
    correo = models.CharField()
    clave = models.CharField()


    def IniciarSesion(self, ):
        pass

    def cerrarSesion(self, ):
        pass

    def actualizarPerfil(self, ):
        pass


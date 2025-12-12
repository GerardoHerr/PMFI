from django.db import models
from django.utils import timezone

class Rol(models.Model):
    nombre = models.CharField(max_length=50)
    isActivo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

class Usuario(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    clave = models.CharField(max_length=200)
    rol = models.ForeignKey(Rol, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.nombre


class ConfiguracionUmbral(models.Model):
    valorMinimo = models.FloatField()
    valorMaximo = models.FloatField()
    fechaConfiguracion = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.valorMinimo} - {self.valorMaximo}"


class Cultivo(models.Model):
    nombreCultivo = models.CharField(max_length=100)
    tipoCultivo = models.CharField(max_length=100)
    familia = models.CharField(max_length=100)
    semilla = models.CharField(max_length=100)
    configuracion = models.ForeignKey(
        ConfiguracionUmbral, on_delete=models.CASCADE, related_name="cultivos"
    )

    def __str__(self):
        return self.nombreCultivo


class VariableAmbiental(models.Model):
    nombre = models.CharField(max_length=100)
    unidad = models.CharField(max_length=30)

    def __str__(self):
        return self.nombre


class Sensor(models.Model):
    tipoSensor = models.CharField(max_length=100)
    estado = models.CharField(max_length=30)
    ubicacion = models.CharField(max_length=100)
    variable = models.ForeignKey(VariableAmbiental, on_delete=models.CASCADE)

    def __str__(self):
        return self.tipoSensor


class DatoSensor(models.Model):
    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE, related_name="datos")
    valor = models.FloatField()
    fechaRegistro = models.DateField(default=timezone.now)
    horaRegistro = models.TimeField(default=timezone.now)

    def obtener_valor(self):
        return self.valor

    def __str__(self):
        return f"{self.sensor.tipoSensor}: {self.valor}"


class Plantacion(models.Model):
    nombre = models.CharField(max_length=100)
    fechaRegistro = models.DateField(default=timezone.now)
    espacio = models.FloatField()
    cultivo = models.ForeignKey(Cultivo, on_delete=models.CASCADE)
    sensores = models.ManyToManyField(Sensor, related_name="plantaciones")

    def __str__(self):
        return self.nombre

    def excede_valor_umbral(self, dato: DatoSensor):
        min_v = self.cultivo.configuracion.valorMinimo
        max_v = self.cultivo.configuracion.valorMaximo
        return not (min_v <= dato.valor <= max_v)

    def generar_alerta(self, dato: DatoSensor):
        if self.excede_valor_umbral(dato):
            lista = []
            alerta = Alerta.objects.create(tipoAlerta="Umbral excedido", descripcion=f"Valor {dato.valor} fuera del rango permitido.", estado="Activa")
            recomendacion = Recomendacion.objects.create(descripcion=f"Activar Riego en la plantación {self.nombre}.", fechaEmision=timezone.now())
            lista.append(alerta)
            lista.append(recomendacion)
            return lista
        return None


class Alerta(models.Model):
    tipoAlerta = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=200)
    fechaGeneracion = models.DateField(default=timezone.now)
    estado = models.CharField(max_length=50)

    def __str__(self):
        return self.tipoAlerta

class Recomendacion(models.Model):
    descripcion = models.CharField(max_length=200)
    fechaEmision = models.DateField(default=timezone.now)

    def __str__(self):
        return self.descripcion

class Accion(models.Model):
    tipoAccion = models.CharField(max_length=100)
    fechaEjecucion = models.DateField(default=timezone.now)

    def ejecutarAccion(self):
        pass

    def __str__(self):
        return self.tipoAccion
    
class ConfiguracionTomaDecision(models.Model):
    class Meta:
        pass

    tipoConfiguracion = models.CharField()
    criterioDecision = models.CharField()
    fechaConfiguracion = models.DateField()
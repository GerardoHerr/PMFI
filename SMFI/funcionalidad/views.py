from django.shortcuts import render
from .forms import SimulacionForm
from .models import Plantacion, DatoSensor, Sensor

# Create your views here.
def simulacion_lectura(request, plantacion_id):
    plantacion = Plantacion.objects.get(id=plantacion_id)
    mensaje = None
    alerta = None
    recomendacion = None

    if request.method == 'POST':
        form = SimulacionForm(request.POST)
        if form.is_valid():
            valor = form.cleaned_data['valor']

            sensor = plantacion.sensores.first()  
            
            dato = DatoSensor.objects.create(
                sensor=sensor,
                valor=valor
            )
            
            lista = plantacion.generar_alerta(dato)  
            print("Lista de alertas y recomendaciones:", lista)
            alerta = lista[0] if lista else None
            recomendacion = lista[1] if lista and len(lista) > 1 else None

            if alerta:
                mensaje = f"Alerta generada: {alerta.descripcion} - Recomendación: {recomendacion.descripcion}"
            else:
                mensaje = f"Valor dentro del rango permitido. {dato.valor}"

    else: 
        form = SimulacionForm()
    
    return render(request, "simulacionFuncionalidad.html", {
        "plantacion": plantacion,
        "form": form,
        "mensaje": mensaje,
        "alerta": alerta,
        "recomendacion": recomendacion
        })
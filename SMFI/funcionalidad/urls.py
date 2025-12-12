from django.urls import path
from .views import simulacion_lectura

urlpatterns = [
    path('simular/<int:plantacion_id>/', simulacion_lectura, name="simular-lectura")
]
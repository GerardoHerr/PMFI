from django import forms 

class SimulacionForm(forms.Form):
    valor = forms.FloatField(label='Valor del Sensor')
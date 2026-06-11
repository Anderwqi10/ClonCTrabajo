from django import forms
from .models import PerfilCandidato, Perfil, OfertaTrabajo

class PerfilCandidatoForm(forms.ModelForm):
    class Meta:
        model = PerfilCandidato
        fields = ['descripcion', 'experiencia', 'ubicacion', 'disponibilidad', 'curriculum']

class OfertaTrabajoForm(forms.ModelForm):
    class Meta:
        model = OfertaTrabajo
        fields = ['titulo', 'descripcion', 'salario', 'ubicacion', 'modalidad']




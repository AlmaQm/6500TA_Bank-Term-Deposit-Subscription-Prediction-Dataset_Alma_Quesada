from django import forms
import re

class ContactoForm(forms.Form):
    nombre = forms.CharField(
        label="Nombre completo",
        max_length=100,
        help_text="Solo letras y espacios."
    )
    email = forms.EmailField(
        label="Correo electronico",
        help_text="Introduzca un correo válido (ejemplo: texto@dominio.com)"
    )
    telefono = forms.CharField(
        label="Teléfono",
        max_length=11,
        help_text="Formatos válidos: 666 666 666 o +34 666 666 666",
        widget=forms.TextInput(attrs={'placeholder': 'Ej: +34 666 666 666'})
    )

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre']
        if not re.match(r'^[A-Za-zÁÉÍÓÚáéíóúÑñ\s]+$', nombre):
            raise forms.ValidationError("El nombre solo peude contener letras y espacios")
            return nombre
    
    def clean_telefono(self):
        telefono = self.cleaned_data['telefono']
        if not re.match(r'^(?:\+?\d{1,3})?\s?\d{9}$', telefono):
            raise forms.ValidationError("El formato de telefono no es válido. Ej 666 666 666 o +34 666 666 666")
        return telefono
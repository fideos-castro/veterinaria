from django import forms
from .models import Personas

class RegistroForm(forms.ModelForm):
    confirmar = forms.CharField(widget=forms.PasswordInput(), label='Confirmar contraseña')

    class Meta:
        model = Personas
        fields = ['nombre', 'apellido', 'contraseña']
        widgets = {
            'contraseña': forms.PasswordInput(),
        }

    def clean(self):
        cleaned_data = super().clean()
        contraseña = cleaned_data.get('contraseña')
        confirmar = cleaned_data.get('confirmar')

        if contraseña and confirmar and contraseña != confirmar:
            self.add_error('confirmar', 'Las contraseñas no coinciden.')

        return cleaned_data
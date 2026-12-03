
from django import forms
from catequesis.models import Participante


class ParticipanteForm(forms.ModelForm):

    class Meta:
        model = Participante
        fields = [
            "nombres",
            "apellidos",
            "cedula",
            "fecha_nacimiento",
            "representante",
        ]

        widgets = {
            "fecha_nacimiento": forms.DateInput(
                attrs={"type": "date"}
            ),
        }

    def clean_cedula(self):
        cedula = self.cleaned_data["cedula"]

        if not cedula.isdigit() or len(cedula) != 10:
            raise forms.ValidationError(
                "La cédula debe contener 10 números."
            )

        return cedula

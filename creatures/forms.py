from django import forms
from django.core.exceptions import ValidationError

from .models import Creature


class CreatureForm(forms.ModelForm):
    class Meta:
        model = Creature
        fields = [
            'name',
            'element',
            'field_description',
            'hp',
            'attack',
            'defense',
            'speed',
            'special_attack',
            'special_defense',
        ]
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ej: Voltaris',
            }),
            'element': forms.Select(attrs={
                'class': 'form-select',
            }),
            'field_description': forms.Textarea(attrs={
                'class': 'form-textarea',
                'rows': 5,
                'placeholder': 'Describe el comportamiento, hallazgos y observaciones de campo.',
            }),
            'hp': forms.NumberInput(attrs={'class': 'form-input', 'min': 1, 'max': 100}),
            'attack': forms.NumberInput(attrs={'class': 'form-input', 'min': 1, 'max': 100}),
            'defense': forms.NumberInput(attrs={'class': 'form-input', 'min': 1, 'max': 100}),
            'speed': forms.NumberInput(attrs={'class': 'form-input', 'min': 1, 'max': 100}),
            'special_attack': forms.NumberInput(attrs={'class': 'form-input', 'min': 1, 'max': 100}),
            'special_defense': forms.NumberInput(attrs={'class': 'form-input', 'min': 1, 'max': 100}),
        }
        labels = {
            'name': 'Nombre',
            'element': 'Elemento',
            'field_description': 'Descripción de campo',
            'hp': 'HP',
            'attack': 'Ataque',
            'defense': 'Defensa',
            'speed': 'Velocidad',
            'special_attack': 'Ataque especial',
            'special_defense': 'Defensa especial',
        }

    def clean_name(self):
        name = self.cleaned_data['name'].strip()
        if len(name) < 2:
            raise ValidationError('El nombre debe tener al menos 2 caracteres.')
        return name

    def clean(self):
        cleaned_data = super().clean()

        stats = [
            cleaned_data.get('hp'),
            cleaned_data.get('attack'),
            cleaned_data.get('defense'),
            cleaned_data.get('speed'),
            cleaned_data.get('special_attack'),
            cleaned_data.get('special_defense'),
        ]

        if all(stat is not None for stat in stats):
            if len(set(stats)) == 1 and stats[0] == 1:
                raise ValidationError(
                    'No dejes todas las estadísticas en 1. Ingresa valores reales para la criatura.'
                )

        return cleaned_data
from django.db import models


class ElementChoices(models.TextChoices):
    FIRE = 'fire', 'Fuego'
    WATER = 'water', 'Agua'
    EARTH = 'earth', 'Tierra'
    LIGHTNING = 'lightning', 'Rayo'
    SHADOW = 'shadow', 'Sombra'
    CRYSTAL = 'crystal', 'Cristal'
    WIND = 'wind', 'Viento'
    ICE = 'ice', 'Hielo'


class Creature(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name='nombre',
    )
    element = models.CharField(
        max_length=20,
        choices=ElementChoices.choices,
        verbose_name='elemento',
    )
    field_description = models.TextField(
        verbose_name='descripción de campo',
    )

    class Meta:
        ordering = ['name']
        verbose_name = 'criatura'
        verbose_name_plural = 'criaturas'

    def __str__(self):
        return self.name
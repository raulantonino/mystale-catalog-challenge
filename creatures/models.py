from django.core.validators import MaxValueValidator, MinValueValidator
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


class ThreatLevelChoices(models.TextChoices):
    D = 'D', 'D'
    C = 'C', 'C'
    B = 'B', 'B'
    A = 'A', 'A'
    S = 'S', 'S'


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
    threat_level = models.CharField(
        max_length=1,
        choices=ThreatLevelChoices.choices,
        default=ThreatLevelChoices.D,
        editable=False,
        verbose_name='nivel de amenaza',
    )
    hp = models.PositiveSmallIntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(100)],
        verbose_name='hp',
    )
    attack = models.PositiveSmallIntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(100)],
        verbose_name='ataque',
    )
    defense = models.PositiveSmallIntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(100)],
        verbose_name='defensa',
    )
    speed = models.PositiveSmallIntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(100)],
        verbose_name='velocidad',
    )
    special_attack = models.PositiveSmallIntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(100)],
        verbose_name='ataque especial',
    )
    special_defense = models.PositiveSmallIntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(100)],
        verbose_name='defensa especial',
    )

    class Meta:
        ordering = ['name']
        verbose_name = 'criatura'
        verbose_name_plural = 'criaturas'

    def __str__(self):
        return self.name

    @property
    def average_stats(self):
        stats = [
            self.hp,
            self.attack,
            self.defense,
            self.speed,
            self.special_attack,
            self.special_defense,
        ]
        return round(sum(stats) / len(stats), 2)

    def calculate_threat_level(self):
        average = self.average_stats

        if average >= 85:
            return ThreatLevelChoices.S
        if average >= 65:
            return ThreatLevelChoices.A
        if average >= 45:
            return ThreatLevelChoices.B
        if average >= 25:
            return ThreatLevelChoices.C
        return ThreatLevelChoices.D

    def save(self, *args, **kwargs):
        self.threat_level = self.calculate_threat_level()
        super().save(*args, **kwargs)
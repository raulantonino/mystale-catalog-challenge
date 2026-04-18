from django.test import TestCase
from django.urls import reverse

from .forms import CreatureForm
from .models import Creature, ElementChoices, ThreatLevelChoices


class CreatureModelTests(TestCase):
    def test_str_returns_name(self):
        creature = Creature.objects.create(
            name='Voltaris',
            element=ElementChoices.LIGHTNING,
            field_description='Entidad eléctrica de prueba.',
        )
        self.assertEqual(str(creature), 'Voltaris')

    def test_relevant_defaults_are_applied(self):
        creature = Creature.objects.create(
            name='Pebblit',
            element=ElementChoices.EARTH,
            field_description='Criatura creada solo con campos base.',
        )

        self.assertEqual(creature.hp, 1)
        self.assertEqual(creature.attack, 1)
        self.assertEqual(creature.defense, 1)
        self.assertEqual(creature.speed, 1)
        self.assertEqual(creature.special_attack, 1)
        self.assertEqual(creature.special_defense, 1)
        self.assertEqual(creature.threat_level, ThreatLevelChoices.D)

    def test_average_stats_property(self):
        creature = Creature.objects.create(
            name='Aquelys',
            element=ElementChoices.WATER,
            field_description='Criatura acuática de prueba.',
            hp=60,
            attack=70,
            defense=80,
            speed=50,
            special_attack=90,
            special_defense=100,
        )

        self.assertEqual(creature.average_stats, 75.0)

    def test_threat_level_is_calculated_on_save(self):
        creature = Creature.objects.create(
            name='Solvulcan',
            element=ElementChoices.FIRE,
            field_description='Criatura de amenaza crítica.',
            hp=90,
            attack=92,
            defense=88,
            speed=95,
            special_attack=94,
            special_defense=91,
        )

        self.assertEqual(creature.threat_level, ThreatLevelChoices.S)

    def test_threat_level_changes_when_stats_change(self):
        creature = Creature.objects.create(
            name='Noctyss',
            element=ElementChoices.SHADOW,
            field_description='Entidad umbría de prueba.',
            hp=70,
            attack=72,
            defense=68,
            speed=74,
            special_attack=71,
            special_defense=69,
        )
        self.assertEqual(creature.threat_level, ThreatLevelChoices.A)

        creature.hp = 20
        creature.attack = 22
        creature.defense = 18
        creature.speed = 24
        creature.special_attack = 19
        creature.special_defense = 21
        creature.save()

        self.assertEqual(creature.threat_level, ThreatLevelChoices.D)


class CreatureFormTests(TestCase):
    def get_valid_data(self):
        return {
            'name': 'Cryostrax',
            'element': ElementChoices.ICE,
            'field_description': 'Entidad criogénica de alto riesgo.',
            'hp': 88,
            'attack': 84,
            'defense': 86,
            'speed': 82,
            'special_attack': 91,
            'special_defense': 89,
        }

    def test_form_is_valid_with_valid_data(self):
        form = CreatureForm(data=self.get_valid_data())
        self.assertTrue(form.is_valid())

    def test_form_is_invalid_with_empty_data(self):
        form = CreatureForm(data={})
        self.assertFalse(form.is_valid())
        self.assertIn('name', form.errors)
        self.assertIn('element', form.errors)
        self.assertIn('field_description', form.errors)

    def test_form_rejects_name_shorter_than_two_characters(self):
        data = self.get_valid_data()
        data['name'] = 'A'

        form = CreatureForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn('name', form.errors)

    def test_form_rejects_all_stats_equal_to_one(self):
        data = self.get_valid_data()
        data.update({
            'hp': 1,
            'attack': 1,
            'defense': 1,
            'speed': 1,
            'special_attack': 1,
            'special_defense': 1,
        })

        form = CreatureForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn('__all__', form.errors)

    def test_form_rejects_stat_above_100(self):
        data = self.get_valid_data()
        data['hp'] = 101

        form = CreatureForm(data=data)

        self.assertFalse(form.is_valid())
        self.assertIn('hp', form.errors)


class CreatureViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.fire_s = Creature.objects.create(
            name='Solvulcan',
            element=ElementChoices.FIRE,
            field_description='Entidad ígnea crítica.',
            hp=90,
            attack=92,
            defense=88,
            speed=95,
            special_attack=94,
            special_defense=91,
        )
        cls.water_b = Creature.objects.create(
            name='Aquelys',
            element=ElementChoices.WATER,
            field_description='Entidad acuática equilibrada.',
            hp=50,
            attack=55,
            defense=52,
            speed=58,
            special_attack=54,
            special_defense=51,
        )
        cls.shadow_d = Creature.objects.create(
            name='Gloamlet',
            element=ElementChoices.SHADOW,
            field_description='Entidad umbría de baja amenaza.',
            hp=12,
            attack=18,
            defense=15,
            speed=21,
            special_attack=10,
            special_defense=14,
        )

    def test_list_view_returns_200_and_uses_correct_template(self):
        response = self.client.get(reverse('creatures:list'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'creatures/creature_list.html')

    def test_detail_view_returns_200_and_uses_correct_template(self):
        response = self.client.get(reverse('creatures:detail', args=[self.fire_s.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'creatures/creature_detail.html')

    def test_create_view_get_returns_200_and_uses_correct_template(self):
        response = self.client.get(reverse('creatures:create'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'creatures/creature_form.html')

    def test_create_view_post_creates_creature_and_redirects(self):
        response = self.client.post(
            reverse('creatures:create'),
            data={
                'name': 'Tempestron',
                'element': ElementChoices.LIGHTNING,
                'field_description': 'Entidad eléctrica crítica.',
                'hp': 91,
                'attack': 89,
                'defense': 88,
                'speed': 96,
                'special_attack': 92,
                'special_defense': 90,
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('creatures:list'))
        self.assertTrue(Creature.objects.filter(name='Tempestron').exists())

        creature = Creature.objects.get(name='Tempestron')
        self.assertEqual(creature.threat_level, ThreatLevelChoices.S)

    def test_update_view_recalculates_threat_level(self):
        response = self.client.post(
            reverse('creatures:update', args=[self.water_b.pk]),
            data={
                'name': 'Aquelys',
                'element': ElementChoices.WATER,
                'field_description': 'Entidad acuática mejorada.',
                'hp': 90,
                'attack': 91,
                'defense': 89,
                'speed': 88,
                'special_attack': 94,
                'special_defense': 92,
            },
        )

        self.assertEqual(response.status_code, 302)
        self.water_b.refresh_from_db()
        self.assertEqual(self.water_b.threat_level, ThreatLevelChoices.S)

    def test_filter_by_element(self):
        response = self.client.get(reverse('creatures:list'), {'element': ElementChoices.FIRE})

        creatures = response.context['creatures']

        self.assertEqual(response.status_code, 200)
        self.assertEqual(creatures.count(), 1)
        self.assertEqual(creatures.first().name, 'Solvulcan')

    def test_filter_by_threat_level(self):
        response = self.client.get(reverse('creatures:list'), {'threat_level': ThreatLevelChoices.D})

        creatures = response.context['creatures']

        self.assertEqual(response.status_code, 200)
        self.assertEqual(creatures.count(), 1)
        self.assertEqual(creatures.first().name, 'Gloamlet')

    def test_filter_by_element_and_threat_level(self):
        response = self.client.get(
            reverse('creatures:list'),
            {
                'element': ElementChoices.WATER,
                'threat_level': ThreatLevelChoices.B,
            },
        )

        creatures = response.context['creatures']

        self.assertEqual(response.status_code, 200)
        self.assertEqual(creatures.count(), 1)
        self.assertEqual(creatures.first().name, 'Aquelys')

    def test_list_is_ordered_by_threat_desc_then_name(self):
        response = self.client.get(reverse('creatures:list'))
        names = list(response.context['creatures'].values_list('name', flat=True))

        self.assertEqual(names, ['Solvulcan', 'Aquelys', 'Gloamlet'])
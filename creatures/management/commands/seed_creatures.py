from django.core.management.base import BaseCommand
from django.db import transaction

from creatures.models import Creature, ElementChoices


TIER_ORDER = ["D", "C", "B", "A", "S"]

TIER_NOTES = {
    "D": "Registro de baja amenaza, con comportamiento controlable y capacidad ofensiva reducida.",
    "C": "Registro de amenaza moderada-baja, con buen potencial de supervivencia en campo.",
    "B": "Registro de amenaza media, con capacidades ofensivas y defensivas equilibradas.",
    "A": "Registro de alta amenaza, con rendimiento sobresaliente en combate y reacción.",
    "S": "Registro de amenaza crítica, con desempeño excepcional y gran peligrosidad operativa.",
}

STAT_PATTERNS = {
    "D": [
        (12, 18, 15, 21, 10, 14),
        (20, 11, 18, 9, 16, 13),
        (17, 14, 22, 12, 19, 11),
        (23, 10, 16, 18, 12, 15),
        (9, 24, 13, 17, 11, 18),
        (14, 16, 20, 12, 13, 22),
        (18, 12, 14, 23, 10, 16),
        (11, 19, 17, 15, 12, 20),
    ],
    "C": [
        (29, 34, 31, 39, 33, 30),
        (36, 28, 35, 32, 41, 30),
        (33, 37, 29, 31, 35, 40),
        (42, 30, 34, 28, 32, 36),
        (31, 40, 28, 35, 34, 29),
        (38, 33, 36, 27, 30, 35),
        (35, 29, 41, 30, 32, 34),
        (30, 36, 33, 38, 28, 31),
    ],
    "B": [
        (50, 56, 48, 62, 54, 51),
        (58, 49, 55, 52, 60, 47),
        (53, 61, 50, 57, 48, 59),
        (62, 51, 58, 46, 55, 52),
        (49, 60, 52, 56, 57, 50),
        (55, 54, 61, 48, 53, 58),
        (57, 52, 49, 60, 56, 54),
        (51, 58, 54, 53, 62, 48),
    ],
    "A": [
        (68, 74, 71, 82, 76, 69),
        (79, 70, 75, 68, 81, 72),
        (73, 80, 69, 77, 74, 78),
        (82, 71, 77, 66, 73, 75),
        (70, 78, 72, 76, 79, 68),
        (76, 73, 81, 69, 71, 80),
        (74, 69, 78, 81, 72, 76),
        (71, 77, 73, 79, 80, 70),
    ],
    "S": [
        (88, 92, 90, 96, 94, 89),
        (95, 87, 93, 90, 91, 96),
        (90, 98, 88, 94, 92, 89),
        (97, 89, 95, 88, 93, 90),
        (89, 94, 91, 97, 90, 95),
        (93, 90, 97, 89, 96, 88),
        (91, 96, 89, 95, 88, 94),
        (94, 88, 92, 91, 97, 90),
    ],
}

ELEMENT_CATALOG = [
    {
        "element": ElementChoices.FIRE,
        "descriptor": "Entidad ígnea asociada a pulsos térmicos, combustión espontánea controlada y alta agresividad en zonas secas.",
        "names": {
            "D": "Cindersprout",
            "C": "Ashflare",
            "B": "Pyronox",
            "A": "Cindrake",
            "S": "Solvulcan",
        },
    },
    {
        "element": ElementChoices.WATER,
        "descriptor": "Entidad hidrocinética de lectura inestable, con gran adaptación a humedad y comportamiento reactivo frente a vibraciones.",
        "names": {
            "D": "Dewlet",
            "C": "Mistmora",
            "B": "Aquelys",
            "A": "Tiderael",
            "S": "Abyssor",
        },
    },
    {
        "element": ElementChoices.EARTH,
        "descriptor": "Organismo mineral-biológico de gran densidad, resistencia física elevada y desplazamiento condicionado por el terreno.",
        "names": {
            "D": "Pebblit",
            "C": "Rootbasalt",
            "B": "Terragorn",
            "A": "Stonewake",
            "S": "Monolythar",
        },
    },
    {
        "element": ElementChoices.LIGHTNING,
        "descriptor": "Criatura electromagnética de reacción veloz, sensible a tormentas y a estructuras con fuerte interferencia energética.",
        "names": {
            "D": "Sparkit",
            "C": "Staticlash",
            "B": "Voltaris",
            "A": "Stormveil",
            "S": "Tempestron",
        },
    },
    {
        "element": ElementChoices.SHADOW,
        "descriptor": "Entidad umbría de baja reflectancia, con firma energética irregular y capacidad de desorientación visual en campo.",
        "names": {
            "D": "Gloamlet",
            "C": "Duskmire",
            "B": "Noctyss",
            "A": "Umbralith",
            "S": "Eclipseon",
        },
    },
    {
        "element": ElementChoices.CRYSTAL,
        "descriptor": "Forma cristalina resonante, con estructura rígida, defensa pasiva alta y descargas focalizadas de energía refractada.",
        "names": {
            "D": "Glassprig",
            "C": "Prismbud",
            "B": "Crystara",
            "A": "Shardvine",
            "S": "Lumicryst",
        },
    },
    {
        "element": ElementChoices.WIND,
        "descriptor": "Especimen aéreo de alta movilidad, especializado en evasión, cambios bruscos de trayectoria y presión cinética.",
        "names": {
            "D": "Breezeling",
            "C": "Galecrest",
            "B": "Zephiral",
            "A": "Skyrake",
            "S": "Aerolith",
        },
    },
    {
        "element": ElementChoices.ICE,
        "descriptor": "Entidad criogénica capaz de alterar la temperatura del entorno, ralentizar objetivos y consolidar defensas frías.",
        "names": {
            "D": "Frostnip",
            "C": "Rimeclaw",
            "B": "Glacira",
            "A": "Wintermaw",
            "S": "Cryostrax",
        },
    },
]


def build_creatures_data():
    creatures = []

    for element_index, element_data in enumerate(ELEMENT_CATALOG):
        for tier_index, tier in enumerate(TIER_ORDER):
            pattern_index = (element_index * 2 + tier_index) % len(STAT_PATTERNS[tier])
            hp, attack, defense, speed, special_attack, special_defense = STAT_PATTERNS[tier][pattern_index]

            creatures.append(
                {
                    "name": element_data["names"][tier],
                    "element": element_data["element"],
                    "field_description": (
                        f"{element_data['descriptor']} "
                        f"{TIER_NOTES[tier]}"
                    ),
                    "hp": hp,
                    "attack": attack,
                    "defense": defense,
                    "speed": speed,
                    "special_attack": special_attack,
                    "special_defense": special_defense,
                }
            )

    return creatures


CREATURES_DATA = build_creatures_data()


class Command(BaseCommand):
    help = "Create demo creatures for the Mystale challenge."

    def add_arguments(self, parser):
        parser.add_argument(
            "--reset",
            action="store_true",
            help="Delete existing creatures before seeding.",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        reset = options["reset"]

        if reset:
            deleted_count, _ = Creature.objects.all().delete()
            self.stdout.write(
                self.style.WARNING(f"Se eliminaron {deleted_count} registros existentes.")
            )

        created_count = 0
        updated_count = 0

        for creature_data in CREATURES_DATA:
            _, created = Creature.objects.update_or_create(
                name=creature_data["name"],
                defaults=creature_data,
            )
            if created:
                created_count += 1
            else:
                updated_count += 1

        total = Creature.objects.count()

        self.stdout.write(
            self.style.SUCCESS(
                f"Seed completada. Creadas: {created_count}, actualizadas: {updated_count}, total actual: {total}."
            )
        )
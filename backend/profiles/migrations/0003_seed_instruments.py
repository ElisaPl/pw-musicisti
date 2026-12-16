from django.db import migrations

INSTRUMENTS = [
    "Arpa",
    "Basso acustico",
    "Basso elettrico",
    "Batteria",
    "Chitarra acustica",
    "Chitarra classica",
    "Chitarra elettrica",
    "Clarinetto",
    "Contrabbasso",
    "Corno francese",
    "Fagotto",
    "Fisarmonica",
    "Flauto traverso",
    "Glassarmonica",
    "Kalimba",
    "Lira",
    "Liuto",
    "Mandolino",
    "Oboe",
    "Ocarina",
    "Odorofono",
    "Organo",
    "Pianoforte",
    "Sintetizzatore",
    "Tastiera",
    "Tromba",
    "Trombone",
    "Ukulele",
    "Viola",
    "Violino",
    "Violino elettrico",
    "Violoncello",
    "Violoncello barocco",
    "Violoncello elettrico",
    "Xilofono",
]


def seed_instruments(apps, schema_editor):
    Instrument = apps.get_model("profiles", "Instrument")
    Instrument.objects.bulk_create(
        [Instrument(name=name) for name in INSTRUMENTS],
        ignore_conflicts=True,
    )


def remove_instruments(apps, schema_editor):
    Instrument = apps.get_model("profiles", "Instrument")
    Instrument.objects.filter(name__in=INSTRUMENTS).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("profiles", "0002_instrument_profile_instruments"),
    ]

    operations = [
        migrations.RunPython(seed_instruments, remove_instruments),
    ]

from django.db import migrations

GENRES = {
    "Pop": ["Synth-pop", "K-pop", "J-pop"],
    "Rock": ["Hard Rock", "Heavy Metal", "Punk Rock", "Alternative Rock", "Indie Rock", "Grunge"],
    "Hip Hop": ["Rap", "Trap"],
    "R&B (Rhythm and Blues)": ["Soul", "Funk"],
    "Jazz": [],
    "Blues": [],
    "Gospel": [],
    "Reggae": ["Ska", "Dancehall"],
    "Country": [],
    "Folk": ["Afrobeat"],
    "Musica classica": ["Opera"],
    "Musica elettronica": [
        "Techno",
        "House",
        "Deep House",
        "Trance",
        "Drum and Bass",
        "Dubstep",
        "Electro",
        "EDM (Electronic Dance Music)",
        "Disco",
        "Ambient",
        "Lo-fi",
    ],
    "Latin": [
        "Reggaeton",
        "Salsa",
        "Bachata",
        "Merengue",
        "Flamenco",
        "Tango",
        "Bossa Nova",
        "Samba",
    ],
}


def seed_genres(apps, schema_editor):
    Genre = apps.get_model("profiles", "Genre")
    for parent_name, subgenre_names in GENRES.items():
        parent, _ = Genre.objects.get_or_create(name=parent_name)
        for name in subgenre_names:
            Genre.objects.update_or_create(name=name, defaults={"parent": parent})


def remove_genres(apps, schema_editor):
    Genre = apps.get_model("profiles", "Genre")
    names = set(GENRES) | {name for subgenres in GENRES.values() for name in subgenres}
    Genre.objects.filter(name__in=names).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("profiles", "0004_genre"),
    ]

    operations = [
        migrations.RunPython(seed_genres, remove_genres),
    ]

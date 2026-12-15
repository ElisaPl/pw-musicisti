import pytest
from django.contrib.auth import get_user_model

from .models import Genre, Instrument, Profile


@pytest.mark.django_db
def test_utente_puo_avere_piu_profili():
    user = get_user_model().objects.create_user(email="a@b.it", password="password-sicura-123")
    artist = Profile.objects.create(user=user, profile_type=Profile.ProfileType.ARTIST, display_name="Mario")
    band = Profile.objects.create(user=user, profile_type=Profile.ProfileType.BAND, display_name="The Band")

    assert set(user.profiles.all()) == {artist, band}
    assert artist.get_profile_type_display() == "Musicista"
    assert band.get_profile_type_display() == "Band"


@pytest.mark.django_db
def test_profilo_puo_avere_zero_o_piu_strumenti():
    user = get_user_model().objects.create_user(email="a@b.it", password="password-sicura-123")
    profile = Profile.objects.create(user=user, display_name="Mario")

    assert profile.instruments.count() == 0

    chitarra = Instrument.objects.get(name="Chitarra elettrica")
    batteria = Instrument.objects.get(name="Batteria")
    profile.instruments.set([chitarra, batteria])

    assert set(profile.instruments.all()) == {chitarra, batteria}


@pytest.mark.django_db
def test_strumenti_predefiniti_presenti():
    assert Instrument.objects.count() == 34
    assert Instrument.objects.filter(name="Violoncello barocco").exists()


@pytest.mark.django_db
def test_generi_predefiniti_presenti_con_sottogeneri():
    assert Genre.objects.count() == 49
    assert Genre.objects.filter(parent__isnull=True).count() == 13

    rock = Genre.objects.get(name="Rock")
    assert set(rock.subgenres.values_list("name", flat=True)) == {
        "Hard Rock",
        "Heavy Metal",
        "Punk Rock",
        "Alternative Rock",
        "Indie Rock",
        "Grunge",
    }

    electronic = Genre.objects.get(name="Musica elettronica")
    assert electronic.subgenres.filter(name="Techno").exists()
    assert Genre.objects.get(name="Opera").parent.name == "Musica classica"

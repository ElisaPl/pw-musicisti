import pytest
from django.contrib.auth import get_user_model

from .models import Profile


@pytest.mark.django_db
def test_utente_puo_avere_piu_profili():
    user = get_user_model().objects.create_user(email="a@b.it", password="password-sicura-123")
    artist = Profile.objects.create(user=user, profile_type=Profile.ProfileType.ARTIST, display_name="Mario")
    band = Profile.objects.create(user=user, profile_type=Profile.ProfileType.BAND, display_name="The Band")

    assert set(user.profiles.all()) == {artist, band}
    assert artist.get_profile_type_display() == "Musicista"
    assert band.get_profile_type_display() == "Band"

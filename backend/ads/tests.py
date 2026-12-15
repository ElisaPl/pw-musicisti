import pytest
from django.contrib.auth import get_user_model

from profiles.models import Instrument, Profile

from .models import Ad


@pytest.mark.django_db
def test_annuncio_collegato_al_profilo():
    user = get_user_model().objects.create_user(email="a@b.it", password="password-sicura-123")
    profile = Profile.objects.create(
        user=user, profile_type=Profile.ProfileType.BAND, display_name="The Band"
    )
    ad = Ad.objects.create(
        profile=profile,
        title="Cerco batterista",
        description="Per progetto rock.",
        project_type=Ad.ProjectType.STABLE,
    )

    assert list(profile.ads.all()) == [ad]
    assert ad.get_project_type_display() == "Progetto stabile"


@pytest.mark.django_db
def test_annuncio_puo_cercare_zero_o_piu_strumenti():
    user = get_user_model().objects.create_user(email="a@b.it", password="password-sicura-123")
    profile = Profile.objects.create(user=user, display_name="The Band")
    ad = Ad.objects.create(profile=profile, title="Cerco musicisti", description="Progetto rock.")

    assert ad.looking_for_instruments.count() == 0

    batteria = Instrument.objects.get(name="Batteria")
    basso = Instrument.objects.get(name="Basso elettrico")
    ad.looking_for_instruments.set([batteria, basso])

    assert set(ad.looking_for_instruments.all()) == {batteria, basso}

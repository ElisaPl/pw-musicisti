import pytest
from django.contrib.auth import get_user_model


@pytest.mark.django_db
def test_crea_utente_con_email():
    user = get_user_model().objects.create_user(email="Prova@Example.com", password="password-sicura-123")
    assert user.email == "Prova@example.com"
    assert user.check_password("password-sicura-123")
    assert not user.is_staff


@pytest.mark.django_db
def test_me_richiede_login(client):
    assert client.get("/api/accounts/me/").status_code == 403


@pytest.mark.django_db
def test_me_restituisce_utente(client):
    user = get_user_model().objects.create_user(email="a@b.it", password="password-sicura-123")
    client.force_login(user)
    assert client.get("/api/accounts/me/").json()["email"] == "a@b.it"

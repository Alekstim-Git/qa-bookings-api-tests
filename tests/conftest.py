import pytest

from api.auth_api import AuthApi
from api.bookings_api import BookingsApi
from config import ADMIN, BASE_URL, USER
from data.builders import booking_payload


def get_token(auth_api, credentials):
    response = auth_api.login(credentials)
    assert response.status_code == 200
    return response.json()["accessToken"]

@pytest.fixture
def base_url():
    return BASE_URL

@pytest.fixture
def auth_api(base_url):
    return AuthApi(base_url)

@pytest.fixture
def user_token(auth_api):
    return get_token(auth_api, USER)

@pytest.fixture
def user_bookings_api(base_url, user_token):
    return BookingsApi(base_url, user_token)

@pytest.fixture
def admin_token(auth_api):
    return get_token(auth_api, ADMIN)


@pytest.fixture
def admin_bookings_api(base_url, admin_token):
    return BookingsApi(base_url, admin_token)

@pytest.fixture
def bookings_to_delete(admin_bookings_api):
    ids = []
    yield ids
    not_deleted = []
    for bookings_id in ids:
        response = admin_bookings_api.delete(bookings_id)
        if response.status_code != 204:
            not_deleted.append(f"{bookings_id}: {response.status_code} {response.text}")
        assert not not_deleted, f"Cleanup failed: {not_deleted}"


@pytest.fixture
def new_booking(user_bookings_api, bookings_to_delete):
    payload = booking_payload(nights=2)
    response = user_bookings_api.create(payload)
    assert response.status_code == 201, response.text

    booking = response.json()
    bookings_to_delete.append(booking["id"])
    return booking

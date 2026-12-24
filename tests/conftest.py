import pytest
import requests
from pymongo import MongoClient

from api.auth_api import AuthApi
from api.bookings_api import BookingsApi
from config import ADMIN, BASE_URL, USER, MONGO_URL
from data.builders import booking_payload
from db.bookings_db import BookingsDb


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
    response = user_bookings_api.create(booking_payload())
    assert response.status_code == 201, response.text
    booking = response.json()
    bookings_to_delete.append(booking["id"])
    return booking

@pytest.fixture
def db_name(base_url):
    """Имя базы той сборки, которую тестируем: из GET /api/info."""
    url = f"{base_url}/api/info"
    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException as error:
        raise RuntimeError(
            f"Cannot get database name: {url} is unavailable "
            f"({type(error).__name__})"
        ) from None
    assert response.status_code == 200, (
        f"Cannot get database name: {url} -> "
        f"{response.status_code} {response.text}"
    )
    database = response.json().get("database")
    assert database, f"Cannot get database name: no 'database' in {url}"
    return database


@pytest.fixture
def mongo_client():
    """Одно подключение к MongoDB на весь запуск тестов."""
    client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=5000)
    client.admin.command("ping")
    yield client
    client.close()


@pytest.fixture
def bookings_db(mongo_client, db_name):
    """Коллекция bookings в базе тестируемой сборки."""
    return BookingsDb(mongo_client[db_name])
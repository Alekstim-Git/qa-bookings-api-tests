import pytest

from utils.contract import assert_matches_openapi

pytestmark = pytest.mark.contract


def test_validation_error_contract(user_bookings_api):
    response = user_bookings_api.create({"name": "Only name"})
    assert response.status_code == 400, response.text
    assert_matches_openapi(response, path="/api/bookings", method="post")
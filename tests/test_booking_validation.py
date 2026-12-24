import pytest

from data.builders import booking_payload


@pytest.mark.parametrize(
    "field, value",
    [
        ("roomNumber", 0),
        ("roomNumber", 51),
        ("guests", 3),
    ],
)
def test_invalid_field_is_rejected(
    user_bookings_api, bookings_to_delete, field, value
):
    payload = booking_payload()
    payload[field] = value
    response = user_bookings_api.create(payload)
    if response.status_code == 201:
        bookings_to_delete.append(response.json()["id"])
    assert response.status_code == 400, response.text
    error = response.json()["error"]
    assert error["code"] == "VALIDATION_ERROR"
    assert field in [detail["field"] for detail in error["details"]]


@pytest.mark.parametrize(
    "nights, expected_status",
    [(0, 400), (1, 201), (30, 201), (31, 400)],
)
def test_booking_length_boundaries(
        user_bookings_api, bookings_to_delete, nights, expected_status
):
    payload = booking_payload(nights=nights)
    response = user_bookings_api.create(payload)
    if response.status_code == 201:
        bookings_to_delete.append(response.json()["id"])
    assert response.status_code == expected_status, response.text

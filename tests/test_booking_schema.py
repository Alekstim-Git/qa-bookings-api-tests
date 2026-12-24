import json
from pathlib import Path

import jsonschema

from data.builders import booking_payload

SCHEMAS = Path(__file__).parent.parent / "schemas"


def assert_schema(data, file_name):
    text = (SCHEMAS / file_name).read_text(encoding="utf-8")
    schema = json.loads(text)
    jsonschema.validate(
        instance=data,
        schema=schema,
        format_checker=jsonschema.FormatChecker(),
    )

def test_created_booking_matches_schema(
    user_bookings_api, bookings_to_delete
):
    response = user_bookings_api.create(booking_payload())
    assert response.status_code == 201, response.text
    bookings_to_delete.append(response.json()["id"])
    assert_schema(response.json(), "booking.json")


def test_booking_by_id_matches_schema(user_bookings_api, new_booking):
    response = user_bookings_api.get(new_booking["id"])
    assert response.status_code == 200, response.text
    assert_schema(response.json(), "booking.json")
from data.builders import booking_payload


def test_create_booking(user_bookings_api, bookings_to_delete):
    payload = booking_payload(nights=2)
    response = user_bookings_api.create(payload)

    assert response.status_code == 201, response.text
    booking = response.json()
    bookings_to_delete.append(booking["id"])

    assert booking["name"] == payload["name"]
    assert booking["status"] == "pending"
    assert booking["nights"] == 2
    assert booking["totalPrice"] == 2 * 80


def test_get_booking_by_id(user_bookings_api, new_booking):
    response = user_bookings_api.get(new_booking["id"])

    assert response.status_code == 200, response.text
    assert response.json() == new_booking

def test_user_cannot_delete_booking(user_bookings_api, new_booking):
    response = user_bookings_api.delete(new_booking["id"])
    assert response.status_code == 403, response.text
    assert response.json()["error"]["code"] == "FORBIDDEN"
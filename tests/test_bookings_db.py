from data.builders import booking_payload


def test_created_booking_is_saved_in_db(
        user_bookings_api, bookings_to_delete, bookings_db
):
    payload = booking_payload(nights=2)
    response = user_bookings_api.create(payload)
    assert response.status_code == 201, response.text
    booking = response.json()
    bookings_to_delete.append(booking["id"])

    document = bookings_db.find_by_id(booking["id"])
    assert document is not None, f"Booking {booking['id']} is not in MongoDB"
    for field in payload:
        assert document[field] == payload[field], field
    assert document["status"] == "pending"
    assert document["nights"] == 2
    assert document["totalPrice"] == 2 * 80
    assert str(document["ownerId"]) == booking["ownerId"]
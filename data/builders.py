import random
import uuid
from datetime import date, timedelta


def future_dates(nights=2):
    """Случайный период далеко в будущем."""
    check_in = date.today() + timedelta(days=random.randint(200, 2000))
    check_out = check_in + timedelta(days=nights)
    return check_in.isoformat(), check_out.isoformat()


def booking_payload(nights=2):
    """Правильное тело для POST /api/bookings."""
    check_in, check_out = future_dates(nights)
    unique = uuid.uuid4().hex[:8]
    return {
        "name": f"Autotest {unique}",
        "email": f"autotest.{unique}@autotest.qa",
        "roomNumber": random.randint(1, 30),
        "checkIn": check_in,
        "checkOut": check_out,
        "guests": 1,
    }

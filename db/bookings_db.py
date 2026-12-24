from bson import ObjectId


class BookingsDb:
    """Чтение коллекции bookings в MongoDB. Только чтение."""

    def __init__(self, database):
        self.collection = database["bookings"]

    def find_by_id(self, booking_id):
        """Документ брони по id из ответа API или None."""
        return self.collection.find_one({"_id": ObjectId(booking_id)})
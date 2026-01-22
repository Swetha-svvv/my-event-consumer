from event_processor import EventProcessor

class FakeDB:
    def __init__(self):
        self.users = []
        self.orders = []

    def insert_user(self, user_id, email):
        self.users.append((user_id, email))

    def insert_order(self, order_id, user_id, amount):
        self.orders.append((order_id, user_id, amount))


def test_user_registration_event():
    db = FakeDB()
    event = {
        "type": "UserRegistrationEvent",
        "payload": {
            "userId": "u1",
            "email": "test@example.com"
        }
    }

    EventProcessor.process_event(event, db)

    assert len(db.users) == 1
    assert db.users[0][1] == "test@example.com"


def test_order_placed_event():
    db = FakeDB()
    event = {
        "type": "OrderPlacedEvent",
        "payload": {
            "orderId": "o1",
            "userId": "u1",
            "amount": 100
        }
    }

    EventProcessor.process_event(event, db)

    assert len(db.orders) == 1
    assert db.orders[0][2] == 100


def test_malformed_event():
    db = FakeDB()
    bad_event = {"bad": "data"}

    EventProcessor.process_event(bad_event, db)

    assert len(db.users) == 0
    assert len(db.orders) == 0

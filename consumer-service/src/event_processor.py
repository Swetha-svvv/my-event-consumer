import logging

logging.basicConfig(level=logging.INFO)

class EventProcessor:

    @staticmethod
    def process_event(event, db):

        if not isinstance(event, dict):
            logging.error("Event is not a dictionary")
            return

        event_type = event.get("type")
        payload = event.get("payload")

        if not event_type or not payload:
            logging.error(f"Malformed event: {event}")
            return

        if event_type == "UserRegistrationEvent":
            user_id = payload.get("userId")
            email = payload.get("email")

            if not user_id or not email:
                logging.error(f"Malformed UserRegistrationEvent: {payload}")
                return

            db.insert_user(user_id, email)
            logging.info(f"User registered: {user_id}")

        elif event_type == "OrderPlacedEvent":
            order_id = payload.get("orderId")
            user_id = payload.get("userId")
            amount = payload.get("amount")

            if not order_id or not user_id or amount is None:
                logging.error(f"Malformed OrderPlacedEvent: {payload}")
                return

            db.insert_order(order_id, user_id, amount)
            logging.info(f"Order placed: {order_id}")

        else:
            logging.warning(f"Unknown event type: {event_type}")

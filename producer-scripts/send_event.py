import pika
import json
import uuid
import time

connection = pika.BlockingConnection(
    pika.ConnectionParameters("localhost")
)
channel = connection.channel()
channel.queue_declare(queue="event_queue", durable=True)

# 1️⃣ Send UserRegistrationEvent
user_id = str(uuid.uuid4())

user_event = {
    "type": "UserRegistrationEvent",
    "payload": {
        "userId": user_id,
        "email": "orderuser@example.com"
    }
}

channel.basic_publish(
    exchange="",
    routing_key="event_queue",
    body=json.dumps(user_event)
)

print("UserRegistrationEvent sent")

time.sleep(1)

# 2️⃣ Send OrderPlacedEvent
order_event = {
    "type": "OrderPlacedEvent",
    "payload": {
        "orderId": str(uuid.uuid4()),
        "userId": user_id,
        "amount": 499.99
    }
}

channel.basic_publish(
    exchange="",
    routing_key="event_queue",
    body=json.dumps(order_event)
)

print("OrderPlacedEvent sent")

connection.close()

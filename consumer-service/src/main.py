import pika
import json
from event_processor import EventProcessor
from db_manager import DBManager

DBManager.connect()

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host="rabbitmq")
)

channel = connection.channel()
channel.queue_declare(queue='event_queue', durable=True)

def callback(ch, method, properties, body):
    try:
        event = json.loads(body)
        EventProcessor.process_event(event, DBManager)
        ch.basic_ack(method.delivery_tag)
    except Exception as e:
        print("Error:", e)
        ch.basic_ack(method.delivery_tag)

channel.basic_consume(
    queue='event_queue',
    on_message_callback=callback
)

print("Waiting for messages...")
channel.start_consuming()

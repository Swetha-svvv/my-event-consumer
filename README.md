# My Event Consumer

## Overview

This project implements a **containerized, event-driven consumer service** that listens to a message queue, processes events asynchronously, and persists data to a database. It demonstrates core microservices concepts such as **decoupling, reliability, retries, idempotency, and testing**, all orchestrated with **Docker Compose**.

**Events handled**:

* `UserRegistrationEvent` → persists users
* `OrderPlacedEvent` → persists orders

**Tech stack**:

* Language: **Python**
* Message Queue: **RabbitMQ**
* Database: **PostgreSQL**
* Containerization: **Docker, Docker Compose**
* Testing: **pytest**

---

## Architecture

```
Producer Script  -->  RabbitMQ  -->  Consumer Service  -->  PostgreSQL
```

* Producer publishes JSON events to a durable RabbitMQ queue
* Consumer subscribes to the queue and processes messages independently
* Database is initialized automatically on startup
* The consumer includes retry logic for transient DB failures

---

## Project Structure

```
my-event-consumer/
├── consumer-service/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── src/
│   │   ├── main.py
│   │   ├── event_processor.py
│   │   └── db_manager.py
│   └── tests/
│       ├── conftest.py
│       └── test_event_processor.py
├── producer-scripts/
│   └── send_event.py
├── docker-compose.yml
├── init.sql
├── .env.example
└── README.md
```

---

## Event Formats

### UserRegistrationEvent

```json
{
  "type": "UserRegistrationEvent",
  "payload": {
    "userId": "uuid-string",
    "email": "user@example.com"
  }
}
```

### OrderPlacedEvent

```json
{
  "type": "OrderPlacedEvent",
  "payload": {
    "orderId": "uuid-string",
    "userId": "uuid-string",
    "amount": 199.99
  }
}
```

---

## Database Schema

The database schema is automatically created at container startup using `init.sql`.

```sql
CREATE TABLE users (
  id VARCHAR(255) PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL
);

CREATE TABLE orders (
  id VARCHAR(255) PRIMARY KEY,
  user_id VARCHAR(255),
  amount NUMERIC
);
```

---

## Running the Application (Local)

### Prerequisites

* Docker
* Docker Compose
* Python 3.x (for producer script & tests)

### Start all services

From the project root:

```bash
docker-compose up --build
```

Services started:

* RabbitMQ → `localhost:5672`
* RabbitMQ UI → `http://localhost:15672` (guest / guest)
* PostgreSQL → `localhost:5432`
* Consumer service → runs continuously

---

## Sending Test Events

Install dependency locally (producer runs outside Docker):

```bash
python -m pip install pika
```

Send both test events:

```bash
python producer-scripts/send_event.py
```

Expected output:

```
UserRegistrationEvent sent
OrderPlacedEvent sent
```

---

## Verifying Database Data

```bash
docker exec -it my-event-consumer-db-1 psql -U user -d event_db
```

```sql
SELECT * FROM users;
SELECT * FROM orders;
```

---

## Error Handling & Reliability

* **Malformed messages** are logged and skipped without crashing the consumer
* **Database retry logic** ensures the consumer waits for DB readiness
* **Idempotent inserts** prevent duplicate data on retries
* Unknown event types are safely ignored with warnings

---

## Testing

### Unit Tests

Unit tests validate core message-processing logic using a fake database.

Run tests:

```bash
python -m pip install pytest
pytest consumer-service/tests
```

Expected result:

```
3 passed
```

---

## Environment Variables

Example variables (`.env.example`):

```
DB_HOST=db
DB_NAME=event_db
DB_USER=user
DB_PASSWORD=password
RABBITMQ_HOST=rabbitmq
RABBITMQ_PORT=5672
```

---

## Key Learnings

* Event-driven architecture & asynchronous processing
* Message queue patterns (work queue)
* Container orchestration with Docker Compose
* Defensive coding with retries and graceful error handling
* Writing unit tests for event-based systems

---

## Author

**Swetha**

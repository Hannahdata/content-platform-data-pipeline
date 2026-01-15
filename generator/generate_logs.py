import json
import random
from datetime import datetime, timedelta
from faker import Faker

fake = Faker()

EVENT_TYPES = ["view", "like", "comment", "share", "subscribe"]

def generate_event():
    return {
        "event_id": fake.uuid4(),
        "user_id": f"u{random.randint(1000, 9999)}",
        "content_id": f"c{random.randint(100, 999)}",
        "author_id": f"a{random.randint(10, 99)}",
        "event_type": random.choice(EVENT_TYPES),
        "event_time": (datetime.utcnow() - timedelta(seconds=random.randint(0, 86400))).isoformat(),
        "device": random.choice(["mobile", "desktop"]),
        "country": random.choice(["US", "CA", "IN"]),
        "session_id": fake.uuid4()
    }

def main():
    events = [generate_event() for _ in range(500)]

    with open("events.json", "w") as f:
        for event in events:
            f.write(json.dumps(event) + "\n")

    print("✅ Generated 500 user events -> events.json")

if __name__ == "__main__":
    main()

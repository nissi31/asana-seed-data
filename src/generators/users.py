import uuid
from faker import Faker
from utils.dates import random_past_datetime
from utils.random_utils import weighted_choice

fake = Faker()

ROLES = ["Engineer", "Engineer", "Engineer", "Manager", "Designer", "Marketer", "Ops"]


def generate_users(conn, organization_id, domain):
    cursor = conn.cursor()
    user_ids = []
    used_emails = set()

    for _ in range(200):
        while True:
            name = fake.name()
            email = name.lower().replace(" ", ".") + "@" + domain
            if email not in used_emails:
                used_emails.add(email)
                break

        user_id = str(uuid.uuid4())

        cursor.execute(
            """
            INSERT INTO users (user_id, organization_id, full_name, email, role, created_at)
            VALUES (?, ?, ?, ?, ?, datetime('now'))
            """,
            (user_id, organization_id, name, email, "member")
        )

        user_ids.append(user_id)

    conn.commit()
    return user_ids

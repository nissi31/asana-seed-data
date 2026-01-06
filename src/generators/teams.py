import uuid
from utils.dates import random_past_datetime

TEAM_NAMES = [
    "Engineering",
    "Marketing",
    "Design",
    "Product",
    "Operations"
]


def generate_teams(conn, organization_id: str):
    cursor = conn.cursor()
    teams = []

    for name in TEAM_NAMES:
        team_id = str(uuid.uuid4())
        created_at = random_past_datetime()

        cursor.execute(
            """
            INSERT INTO teams (team_id, organization_id, name, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (team_id, organization_id, name, created_at)
        )

        teams.append(team_id)

    conn.commit()
    return teams

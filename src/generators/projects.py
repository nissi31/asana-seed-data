import uuid
from utils.dates import random_past_datetime


PROJECT_NAMES = [
    "Q1 Product Roadmap",
    "User Onboarding Improvements",
    "Website Redesign",
    "Marketing Campaign - Spring",
    "Internal Tools Cleanup"
]


def generate_projects(conn, organization_id: str, team_ids: list):
    cursor = conn.cursor()
    projects = []

    for team_id in team_ids:
        for name in PROJECT_NAMES:
            project_id = str(uuid.uuid4())
            created_at = random_past_datetime()

            cursor.execute(
                """
                INSERT INTO projects (project_id, organization_id, team_id, name, description, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (project_id, organization_id, team_id, name, None, created_at)
            )

            projects.append(project_id)

    conn.commit()
    return projects

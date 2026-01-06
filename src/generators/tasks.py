import uuid
import random
from datetime import timedelta
from utils.dates import random_past_datetime
from utils.random_utils import chance


TASK_ACTIONS = ["Fix", "Improve", "Update", "Investigate", "Refactor"]
TASK_OBJECTS = ["login flow", "dashboard", "API", "UI", "performance issue"]


def generate_tasks(conn, project_ids: list, user_ids: list, sections: dict):
    cursor = conn.cursor()

    for project_id in project_ids:
        section_ids = sections[project_id]

        task_count = random.randint(20, 60)

        for _ in range(task_count):
            task_id = str(uuid.uuid4())
            name = f"{random.choice(TASK_ACTIONS)} {random.choice(TASK_OBJECTS)}"
            created_at = random_past_datetime()
            completed = chance(0.65)

            completed_at = None
            if completed:
                completed_at = created_at + timedelta(days=random.randint(1, 14))

            assignee_id = random.choice(user_ids) if chance(0.85) else None
            section_id = random.choice(section_ids)

            cursor.execute(
                """
                INSERT INTO tasks
                (task_id, project_id, section_id, assignee_id, name, description,
                 due_date, completed, created_at, completed_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    task_id,
                    project_id,
                    section_id,
                    assignee_id,
                    name,
                    None,
                    None,
                    completed,
                    created_at,
                    completed_at
                )
            )

    conn.commit()

import os
from pathlib import Path
import uuid
from datetime import datetime

from utils.db import get_db_connection, initialize_database
from generators.teams import generate_teams
from generators.users import generate_users
from generators.projects import generate_projects
from generators.tasks import generate_tasks

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "output" / "asana_simulation.sqlite"
SCHEMA_PATH = BASE_DIR / "schema.sql"

os.makedirs(BASE_DIR / "output", exist_ok=True)

def main():
    print("Starting Asana data generation...")
    print("Database path:", DB_PATH)
    print("Schema path:", SCHEMA_PATH)


    conn = get_db_connection(str(DB_PATH))
    initialize_database(conn, SCHEMA_PATH)

    organization_id = str(uuid.uuid4())
    domain = "example.com"

    conn.execute(
        """
        INSERT INTO organizations (organization_id, name, domain, created_at)
        VALUES (?, ?, ?, ?)
        """,
        (organization_id, "Example SaaS Company", domain, datetime.now())
    )
    conn.commit()

    team_ids = generate_teams(conn, organization_id)
    user_ids = generate_users(conn, organization_id, domain)
    project_ids = generate_projects(conn, organization_id, team_ids)

    sections = {}
    for project_id in project_ids:
        cursor = conn.cursor()
        section_ids = []
        for idx, name in enumerate(["To Do", "In Progress", "Done"], start=1):
            sid = str(uuid.uuid4())
            cursor.execute(
                """
                INSERT INTO sections (section_id, project_id, name, position)
                VALUES (?, ?, ?, ?)
                """,
                (sid, project_id, name, idx)
            )
            section_ids.append(sid)
        sections[project_id] = section_ids

    conn.commit()

    generate_tasks(conn, project_ids, user_ids, sections)


    import random

    cursor = conn.cursor()

    for user_id in user_ids:
        team = random.choice(team_ids)
        cursor.execute(
            "INSERT INTO team_memberships (team_id, user_id, joined_at) VALUES (?, ?, datetime('now'))",
            (team, user_id)
        )

        if random.random() < 0.2:
            second_team = random.choice(team_ids)
            if second_team != team:
                cursor.execute(
                    "INSERT INTO team_memberships (team_id, user_id, joined_at) VALUES (?, ?, datetime('now'))",
                    (second_team, user_id)
                )

    conn.commit()

    cursor.execute("SELECT task_id, assignee_id FROM tasks")
    tasks = cursor.fetchall()

    for task_id, assignee_id in tasks:
        if random.random() < 0.3:
            cursor.execute(
                """
                INSERT INTO subtasks
                (subtask_id, task_id, assignee_id, name, completed, created_at, completed_at)
                VALUES (?, ?, ?, ?, ?, datetime('now'), NULL)
                """,
                (
                    str(uuid.uuid4()),
                    task_id,
                    assignee_id,
                    random.choice(["Add tests", "Update copy", "Fix edge case"]),
                    random.random() < 0.6
                )
            )

    conn.commit()

    COMMENTS = [
        "Working on this now",
        "Blocked due to dependency",
        "Ready for review",
        "Fix pushed, please verify"
    ]

    for task_id, assignee_id in tasks:
        if assignee_id and random.random() < 0.4:
            cursor.execute(
                """
                INSERT INTO comments
                (comment_id, task_id, author_id, content, created_at)
                VALUES (?, ?, ?, ?, datetime('now'))
                """,
                (
                    str(uuid.uuid4()),
                    task_id,
                    assignee_id,
                    random.choice(COMMENTS)
                )
            )

    conn.commit()

    field_defs = [
        ("Priority", "enum"),
        ("Effort", "number"),
        ("Status", "enum")
    ]

    field_ids = []

    for name, ftype in field_defs:
        fid = str(uuid.uuid4())
        field_ids.append(fid)
        cursor.execute(
            """
            INSERT INTO custom_field_definitions
            (field_id, organization_id, name, field_type, created_at)
            VALUES (?, ?, ?, ?, datetime('now'))
            """,
            (fid, organization_id, name, ftype)
        )

    conn.commit()

    for task_id, _ in tasks:
        if random.random() < 0.4:
            for fid in field_ids:
                if random.random() < 0.6:
                    cursor.execute(
                        """
                        INSERT INTO custom_field_values
                        (task_id, field_id, value)
                        VALUES (?, ?, ?)
                        """,
                        (task_id, fid, random.choice(["High", "Medium", "Low", "1", "2", "3"]))
                    )

    conn.commit()

    tag_names = ["bug", "urgent", "backend", "frontend", "follow-up"]
    tag_ids = []

    for name in tag_names:
        tid = str(uuid.uuid4())
        tag_ids.append(tid)
        cursor.execute(
            """
            INSERT INTO tags
            (tag_id, organization_id, name, created_at)
            VALUES (?, ?, ?, datetime('now'))
            """,
            (tid, organization_id, name)
        )

    conn.commit()

    for task_id, _ in tasks:
        if random.random() < 0.25:
            cursor.execute(
                "INSERT INTO task_tags (task_id, tag_id) VALUES (?, ?)",
                (task_id, random.choice(tag_ids))
            )

    conn.commit()

    print("Asana data generation completed.")
    conn.close()

if __name__ == "__main__":
    main()

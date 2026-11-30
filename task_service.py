import uuid
from datetime import UTC, datetime

from file_service import write_file


def add():
    """Given description from user, create a new task and add it to json"""
    description = input("Description: ").lower().capitalize()
    task_id = str(uuid.uuid4())
    now = datetime.now(UTC).isoformat()

    write_file(
        "tasks.json",
        {
            "id": task_id,
            "description": description,
            "status": "open",
            "createdAt": now,
            "updatedAt": now,
        },
    )

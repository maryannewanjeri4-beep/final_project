import json
from pathlib import Path  # safe and modern way of importing files

from models.user import User
from models.project import Project
from models.task import Task


# brings in pythons tools and imports my 3 classes
DATA_FILE = Path("data/tracker.json")


def save_data():
    # from here tracker.json reads them back into a py dict
    data = {
        "users": [u.to_dict() for u in User.all_users],
        "projects": [p.to_dict() for p in Project.all_projects],
        "tasks": [t.to_dict() for t in Task.all_tasks],
    }

    DATA_FILE.parent.mkdir(exist_ok=True)
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=2)


# here we will use a box analogy
def load_data():
    """Load saved tracker data; do nothing for a missing file and fail clearly on bad JSON."""
    try:
        # read data first to see what is inside
        with open(DATA_FILE, "r") as file:
            # translates text inside file into normal python
            data = json.load(file)

    except FileNotFoundError:
        return
    except json.JSONDecodeError:
        raise SystemExit("Data is corrupted . Fix or remove it")

    User.all_users.clear()
    Project.all_projects.clear()
    Task.all_tasks.clear()

    for item in data.get("users", []):
        User.from_dict(item)

    for item in data.get("projects", []):
        Project.from_dict(item)

    for item in data.get("tasks", []):
        Task.from_dict(item)

from models.task import Task

class Project:
    """A project that can hold tasks and belong to a particular user."""

    all_projects = []
    _id_counter = 1

    def __init__(self, title, description="", due_date=None, user_id=None):
        self.id = Project._id_counter
        Project._id_counter += 1

        self.title = title
        self.description = description
        self.due_date = due_date
        self.user_id = user_id
        
        Project.all_projects.append(self)

    @property
    def title(self):
        """Get the project's cleaned title."""
        return self._title

    @title.setter
    def title(self, value):
        """Accept only a useful, non-empty title and trim extra whitespace."""
        if not isinstance(value, str) or len(value.strip()) == 0:
            raise ValueError("Project title must be a non-empty string.")
        self._title = value.strip()

    def add_task(self, task):
        """Attach a task object to this project when such a task list is used."""
        self.tasks.append(task)

    @classmethod
    def find_by_id(cls, project_id):
        """Look for a project with the given ID and return it, or None."""
        for project in cls.all_projects:
            if project.id == project_id:
                return project
        return None

    @classmethod
    def find_by_title(cls, title):
        for project in cls.all_projects:
            if project.title.lower() == title.lower():
                return project
        return None

    @classmethod
    def get_by_user_id(cls, user_id):
        """Return every project currently assigned to the given user ID."""
        return [project for project in cls.all_projects if project.user_id == user_id]

    def get_tasks(self):
        """Find and return tasks that reference this project's ID."""
        return Task.get_by_project_id(self.id)

    
        #into a dict, ready to be saved in the json file
    def to_dict(self):
        """Turn this project into a small dictionary for saving in JSON."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "user_id": self.user_id
        }
    @classmethod
    def from_dict(cls, data):
        """Restore a project from the values saved in the JSON file."""
        #pulls saved values from data
        title = data["title"]
        description = data["description"]
        due_date = data["due_date"]
        user_id = data["user_id"]

        #recreation of a new project object
        project = cls(title, description, due_date, user_id)

        #restore the saved id so new projects don't reuse it
        project.id = data["id"]
        cls._id_counter = max(cls._id_counter, project.id + 1)
        return project
         



    def __repr__(self):
        """Show a short project summary that is easy to read in debugging output."""
        return (
            f"Project(id={self.id}, title='{self.title}', "
            f"due_date='{self.due_date}', tasks={len(self.get_tasks())})"
        )

# object  → to_dict()   → dictionary → JSON file    (saving)
# JSON file → dictionary → from_dict() → object     (loading)

from models.task import Task

class Project:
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
        return self._title

    @title.setter
    def title(self, value):
        if not isinstance(value, str) or len(value.strip()) == 0:
            raise ValueError("Project title must be a non-empty string.")
        self._title = value.strip()

    def add_task(self, task):
        self.tasks.append(task)

    @classmethod
    def find_by_id(cls, project_id):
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
        return [project for project in cls.all_projects if project.user_id == user_id]

    def get_tasks(self):
        return Task.get_by_project_id(self.id)

    def __repr__(self):
        return (
            f"Project(id={self.id}, title='{self.title}', "
            f"due_date='{self.due_date}', tasks={len(self.get_tasks())})"
        )

class Task:
    """A task with a title, status, project link, and optional assignee."""

    all_tasks = []
    _id_counter = 1

    def __init__(self, title, project_id, status="Pending", assigned_to=None):
        self.id = Task._id_counter
        Task._id_counter += 1
#project_id is addititonal
        self.title = title
        self.project_id = project_id
        self.assigned_to = assigned_to
        self.status = status

        Task.all_tasks.append(self)

    @property
    def title(self):
        """Get the task's cleaned title."""
        return self._title

    @title.setter
    def title(self, value):
        if not isinstance(value, str) or len(value.strip()) == 0:
            raise ValueError("Task title must be a non-empty string.")
        self._title = value.strip()

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        """Allow only Pending or Completed so status names stay consistent."""
        if value not in ("Pending", "Completed"):
            raise ValueError("Status must be 'Pending' or 'Completed'.")
        self._status = value

    def task_complete(self):
        """Mark this task as Completed by updating its status property."""
        self.status = "Completed"

    def assign(self, user_name):
        self.assigned_to = user_name

    @classmethod
    def find_by_id(cls, task_id):
        """Find a task with the given ID, or return None when it is absent."""
        for task in cls.all_tasks:
            if task.id == task_id:
                return task
        return None

    @classmethod
    def get_by_project_id(cls, project_id):
        return [task for task in cls.all_tasks if task.project_id == project_id]

 #into a dict, ready to be saved in the json file
    def to_dict(self):
        """Convert this task into a dictionary that can be saved as JSON."""
        return {
            "id": self.id,
            "title": self.title,
            "project_id": self.project_id,
            "status": self.status,
            "assigned_to": self.assigned_to
        }

    @classmethod
    def from_dict(cls, data):
        """Recreate a task from saved JSON values and restore its original ID."""
        task = cls(data["title"], data["project_id"],
                   data["status"], data["assigned_to"])

        #restore the saved id
        task.id = data["id"]
        cls._id_counter = max(cls._id_counter, task.id + 1)
        return task

    
    @classmethod
    def find_by_id(cls, task_id):
        
        for task in cls.all_tasks:
            if task.id == task_id:
                return task
        return None

    def __repr__(self):
        """Return a readable task summary for debugging and console output."""
        assigned = self.assigned_to if self.assigned_to else "Unassigned"
        return (
            f"Task(id={self.id}, title='{self.title}', "
            f"project_id={self.project_id}, status='{self.status}', assigned_to='{assigned}')"
        )

#checks if task is comlete
#you can acess project by its id 
#there is also a label id

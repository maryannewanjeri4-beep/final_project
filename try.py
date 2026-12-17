from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import save_data

alex = User("Alex")
project = Project("CLI Tool", user_id=alex.id)
Task("Implement add-task", project.id)

save_data()
print("Saved")

import sys #uses it to know whch command you ran
import pytest

import main
from models.project import Project
from models.task import Task
from models.user import User
from utils import storage

@pytest.fixture(autouse=True)
def reset_data(monkeypatch, tmp_path):
    # Reset all user data before every test.
    User.all_users.clear()
    Project.all_projects.clear()
    Task.all_tasks.clear()
    User._id_counter = 1
    Project._id_counter = 1
    Task._id_counter = 1

    #storage to a temporary file and deletes it afterwards
    monkeypatch.setattr(storage, "DATA_FILE", tmp_path / "tracker.json")


def run_cli(monkeypatch, *words):#words unpacks args right after main.py
    monkeypatch.setattr(sys, "argv", ["main.py", *words])
    main.main() #runs main function from main.py


#USERS TEST
def test_user_gets_generated_email():
    user = User("Alex")
    assert user.email == "alex@mycode.com"


def test_duplicate_names_get_different_emails():
    first = User("Alex")
    second = User("Alex")
    assert first.email != second.email

def test_blank_name_rejected():
    with pytest.raises(ValueError):
        User("   ")

def test_bad_email_rejected():
    with pytest.raises(ValueError):
        User("Alex", "not-an-email")


#PROJECT & TAKS TESTS -BECAUSE tasks is inside projects
def test_blank_project_title_rejected():
    with pytest.raises(ValueError):
        Project("", user_id=1)

def test_bad_status_rejected():
    task = Task("Write tests", 1)
    with pytest.raises(ValueError):
        task.status = "Kinda done"

def test_complete_task():
    task = Task("Write tests", 1)
    task.task_complete()
    assert task.status == "Completed"

def test_user_project_task_links():
    user = User("Alex")
    project = Project("CLI Tool", user_id=user.id)
    task = Task("Implement add-task", project.id)

    assert user.get_projects() == [project]
    assert project.get_tasks() == [task]


#SAVING AND LOADING TESTS
def test_save_then_load_keeps_data_and_links():
    user = User("Alex")
    project = Project("CLI Tool", user_id=user.id)
    task = Task("Implement add-task", project.id)
    task.task_complete()
    storage.save_data()

    User.all_users.clear()
    Project.all_projects.clear()
    Task.all_tasks.clear()
    storage.load_data()

    assert len(User.all_users) == 1
    assert Task.all_tasks[0].status == "Completed"
    assert User.all_users[0].get_projects()[0].title == "CLI Tool"


def test_load_with_no_file_does_nothing():
    storage.load_data()
    assert User.all_users == []


#CLI COMMAND TESTS
def test_cli_full_workflow(monkeypatch):
    run_cli(monkeypatch, "add-user", "--name", "Alex")
    run_cli(monkeypatch, "add-project", "--user-id", "1", "--title", "CLI Tool")
    run_cli(monkeypatch, "add-task", "--project-id", "1", "--title", "Build it")
    run_cli(monkeypatch, "complete-task", "--task-id", "1")

    assert Task.all_tasks[0].status == "Completed"


def test_cli_unknown_project_gives_error_not_crash(monkeypatch):
    run_cli(monkeypatch, "add-task", "--project-id", "99", "--title", "Ghost")
    assert Task.all_tasks == []
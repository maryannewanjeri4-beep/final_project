import argparse
from rich.console import Console
from rich.table import Table

from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data

#Rich is technically like css styling for terminl do it shouldnt be hard
# Creates a Rich console object so we can print colored messages and neat tables
console = Console()


# HELPER FUNCTION
def find_or_fail(model_class, item_id):
    """Look up an object by ID and stop with a clear error if it is missing."""
    item = model_class.find_by_id(item_id)
    if not item:
        raise ValueError(f"{model_class.__name__} with ID {item_id} not found.")
    return item

# USER COMMANDS 

def add_user(args):
    """Create a user from the CLI arguments and save the updated data."""
    user = User(args.name, args.email)
    save_data()
    console.print(f"[green]Added {user.name} ({user.email}) [ID: {user.id}][/green]")

def list_users(args):
    """Print every saved user, or tell the person when the list is empty."""
    if not User.all_users:
        console.print("[yellow]No users found.[/yellow]")
        return
    for user in User.all_users:
        console.print(f"[cyan]ID {user.id}:[/cyan] {user.name} ({user.email})")

def delete_user(args):
    """Find a user by ID, remove that user, and save the change."""
    # deleting users by their ids
    user = find_or_fail(User, args.user_id)

    User.all_users.remove(user)
    save_data()
    console.print(f"[green]Deleted user {user.name} (ID: {user.id}).[/green]")

# PROJECT COMMANDS

def add_project(args):
    """Build a project for an existing user and save the new project."""
    # links a project to a user
    user = find_or_fail(User, args.user_id)

    project = Project(args.title, args.description, args.due_date, user_id=user.id)

    save_data()
    console.print(f"[green]Added project '{project.title}' (ID: {project.id}) to {user.name}.[/green]")

def list_projects(args):
    """Show all projects with the name of their owner when it is available."""
    # prints projects on basis of who owns what
    if not Project.all_projects:
        console.print("[yellow]No projects found.[/yellow]")
        return

    for p in Project.all_projects:
        owner = User.find_by_id(p.user_id)
        owner_name = owner.name if owner else "Unknown"
        console.print(f"[bold]{p.title}[/bold] - {owner_name}")

def delete_project(args):
    """Remove a project and clean out every task that belonged to it."""
    # deletes a project and all tasks inside it
    project = find_or_fail(Project, args.project_id)

    Task.all_tasks = [t for t in Task.all_tasks if t.project_id != project.id]
    Project.all_projects.remove(project)

    save_data()
    console.print(f"[green]Deleted project '{project.title}' and all its tasks.[/green]")



def edit_project(args):
    """Update whichever project fields were supplied in the command."""
    # updates title, description, or due date if provided
    project = find_or_fail(Project, args.project_id)

    if args.title:
        project.title = args.title
    if args.description:
        project.description = args.description
    if args.due_date:
        project.due_date = args.due_date

    save_data()
    console.print(f"[green]Updated project '{project.title}'.[/green]")

def move_project(args):
    """Change the owner of a project to a different existing user."""
    # gives a project to another user
    project = find_or_fail(Project, args.project_id)
    new_owner = find_or_fail(User, args.new_user_id)

    project.user_id = new_owner.id

    save_data()
    console.print(f"[green]Moved '{project.title}' to {new_owner.name}.[/green]")
    #TASK COMMANDS
def add_task(args):
    """Create a task inside an existing project and save it."""
    # links a new task to an existing project
    project = find_or_fail(Project, args.project_id)

    task = Task(args.title, project_id=project.id, assigned_to=args.assigned_to)
    
    save_data()
    console.print(f"[green]Added task '{task.title}' (ID: {task.id}) to '{project.title}'.[/green]")

def list_tasks(args):
    """Display tasks along with their status, project, and assignee."""
    # prints all tasks and which project each belongs to
    if not Task.all_tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return

    for t in Task.all_tasks:
        parent = Project.find_by_id(t.project_id)
        project_name = parent.title if parent else "Unknown"
        assigned = t.assigned_to if t.assigned_to else "Unassigned"
        console.print(
            f"[cyan]ID {t.id}:[/cyan] {t.title} [{t.status}] — "
            f"Project: {project_name} | Assigned: {assigned}"
        )

def complete_task(args):
    """Mark a task as completed using the task ID from the CLI."""
    # marks a task as Completed by its ID
    task = find_or_fail(Task, args.task_id)

    task.task_complete()
    save_data()
    console.print(f"[green]Completed task '{task.title}' (ID: {task.id}).[/green]")

def edit_task(args):
    """Change the task title, assignee, or status when those options are given."""
    # updates a task's title, assignee, or status if provided
    task = find_or_fail(Task, args.task_id)

    if args.title:
        task.title = args.title  # Triggers @title.setter validation
    if args.assigned_to:
        task.assign(args.assigned_to)
    if args.status:
        task.status = args.status  # Triggers @status.setter validation

    save_data()
    console.print(f"[green]Updated task '{task.title}' (ID: {task.id}).[/green]")


#CLI PARSER ENTRY POINT

def main():
    """Set up the command-line menu, read the arguments, and run the chosen command."""
    parser = argparse.ArgumentParser(description="Task Management CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)



    # User subcommands
    p_add_user = subparsers.add_parser("add-user", help="Create a new user")
    p_add_user.add_argument("--name", required=True)
    p_add_user.add_argument("--email", default=None)
    p_add_user.set_defaults(func=add_user)

    p_list_users = subparsers.add_parser("list-users", help="List all users")
    p_list_users.set_defaults(func=list_users)

    p_del_user = subparsers.add_parser("delete-user", help="Delete a user by ID")
    p_del_user.add_argument("--user-id", type=int, required=True)
    p_del_user.set_defaults(func=delete_user)

    # Project subcommands
    p_add_proj = subparsers.add_parser("add-project", help="Add a project to a user")
    p_add_proj.add_argument("--user-id", type=int, required=True)
    p_add_proj.add_argument("--title", required=True)
    p_add_proj.add_argument("--description", default="No description")
    p_add_proj.add_argument("--due-date", default="TBD")
    p_add_proj.set_defaults(func=add_project)

    p_list_proj = subparsers.add_parser("list-projects", help="List all projects")
    p_list_proj.set_defaults(func=list_projects)

    p_edit_proj = subparsers.add_parser("edit-project", help="Edit a project")
    p_edit_proj.add_argument("--project-id", type=int, required=True)
    p_edit_proj.add_argument("--title")
    p_edit_proj.add_argument("--description")
    p_edit_proj.add_argument("--due-date")
    p_edit_proj.set_defaults(func=edit_project)

    p_move_proj = subparsers.add_parser("move-project", help="Move a project to another user")
    p_move_proj.add_argument("--project-id", type=int, required=True)
    p_move_proj.add_argument("--new-user-id", type=int, required=True)
    p_move_proj.set_defaults(func=move_project)

    p_del_proj = subparsers.add_parser("delete-project", help="Delete a project and its tasks")
    p_del_proj.add_argument("--project-id", type=int, required=True)
    p_del_proj.set_defaults(func=delete_project)

    # Task subcommands
    p_add_task = subparsers.add_parser("add-task", help="Add a task to a project")
    p_add_task.add_argument("--project-id", type=int, required=True)
    p_add_task.add_argument("--title", required=True)
    p_add_task.add_argument("--assigned-to", default=None)
    p_add_task.set_defaults(func=add_task)

    p_list_tasks = subparsers.add_parser("list-tasks", help="List all tasks")
    p_list_tasks.set_defaults(func=list_tasks)

    p_edit_task = subparsers.add_parser("edit-task", help="Edit a task")
    p_edit_task.add_argument("--task-id", type=int, required=True)
    p_edit_task.add_argument("--title")
    p_edit_task.add_argument("--assigned-to")
    p_edit_task.add_argument("--status")
    p_edit_task.set_defaults(func=edit_task)

    p_done_task = subparsers.add_parser("complete-task", help="Mark a task complete")
    p_done_task.add_argument("--task-id", type=int, required=True)
    p_done_task.set_defaults(func=complete_task)

    # Parse & execute
    args = parser.parse_args()
    load_data()
    try:
        args.func(args)
    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")
        console.print("[dim]Tip: run 'python main.py --help' to see the commands.[/dim]")


if __name__ == "__main__":
    main()

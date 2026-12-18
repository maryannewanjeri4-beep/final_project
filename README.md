# PROJECT TRACKER COMMAND LINE

Its function is to manage user and their respective projects and tasks

## FEATURES
1.FOR USERS - create user, list users   and delete users
2. FOR PROJECTS - Create projects,list by id and delete and also edit and also to move projects and to assign them to people
3. FOR TASKS - Add, list, edit and complete tasks, and assign them to people by id

### Extra features
 Generation of an email in accordance to the domain.

 coloured terminal

 Error messages clearly displaying how to get assistance  in getting commands

 ## HOW FILES ARE ORGANISED

 final_project/
├── main.py              # CLI entry point (argparse commands)
├── models/
│   ├── user.py          # Person (base class) and User
│   ├── project.py       # Project
│   └── task.py          # Task
├── utils/
│   └── storage.py       # save_data() and load_data() (JSON)
├── data/                # tracker.json is created here TRACKER.JSON
├── tests/
│   └── test_tracker.py
├── requirements.txt
└── README.md

## HOW TO USE IT

FIRST SETUP THE PY ENVIRONMENT AFTER YOU CLONE
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

#### EXAMPLES

```bash
python main.py add-user --name "Alex"
# Added Alex (alex@mycode.com) [ID: 1]
 
python main.py add-project --user-id 1 --title "CLI Tool"
# Added project 'CLI Tool' (ID: 1) to Alex.
 
python main.py add-task --project-id 1 --title "Write tests" --assigned-to Alex
# Added task 'Write tests' (ID: 1) to 'CLI Tool'.
 
python main.py complete-task --task-id 1
# Completed task 'Write tests' (ID: 1).
 
python main.py list-tasks
```

### things to look out for
 Status can only take PENDING or COMPLETED
 - Deleting a user does not delete their projects, so those projects show an "Unknown" owner.

 - Due dates are stored as text and are not checked for a valid date.

 - No login
  - list-project shows all projects 



## Tests
 
```bash
python -m pytest -v or
python -m pytest
```
## to get all commands
```bash
python main.py --help
```
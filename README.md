# Python ToDo CLI Application

A simple command-line ToDo application written in Python that allows users to create, manage, and persist tasks using JSON file storage.

## Features
```
Add new tasks

View all tasks

Mark tasks as completed

Delete tasks

Rename existing tasks

Input validation for user entries

Automatically saves tasks to disk

Automatically loads saved tasks when the program starts

Unique task IDs for each task
```

## Project Structure
```
python-todo-app/
│
├── main.py
├── tasks.json
├── README.md
│
├── todo/
│   ├── storage.py
│   └── task.py
│ 
└── tests/
    ├── test_main.py
    ├── test_storage.py
    └── test_task.py
```

## File Descriptions
**main.py**
```
Starts the application.

Loads tasks and initializes the program.

Displays the menu.

Handles user interaction.
```
**task.py**
```
Contains task-related operations such as adding, viewing, editing, completing, and deleting tasks.
```
**storage.py**
```
Contains the Task class.

Maintains the next available task ID.

Handles saving and loading tasks from tasks.json.
```
**test_main.py**
```
Contains automated tests for functions in main.py.
```
**test_storage.py**
```
Contains automated tests for functions in storage.py.
```
**test_task.py**
```
Contains automated tests for functions in task.py.
```
**tasks.json**
```
Contains previously added tasks and loads them when the program starts.
```

## Task Structure
Each task contains:
```
An ID

A title

A completion status
```

Example:
```
{ 
    "ID": 1,
    "Title": "Learn Python",
    "Completed": false
}
```

## How to Run
Ensure Python is installed on your system.

Run the application using:

```bash
python3 main.py
```

## Tests
From the main project folder, run the tests using:

```bash
python3 -m unittest discover -s tests -v
```

## Example Menu
```
1. Add Task
2. View Tasks
3. Complete Task
4. Rename Task
5. Delete Task
6. Exit
```

## Example Usage
**Adding a Task**

Enter task title:
```
Learn Python
```

Output:
```
Task added successfully
```

**Completing a Task**

Enter task ID:
```
1
```

Output:

```
Task completed successfully
```
**Viewing Tasks**
```
1. Learn Python [✔]

2. Build ToDo App [x]
```

## Data Persistence
Tasks are stored in a file named tasks.json.

The application automatically:
```
Loads tasks when it starts.

Saves tasks whenever changes are made.
```
This ensures that tasks are preserved even after the program exits.

## Technologies Used
```
Python

JSON
```

## Learning Objectives
This project demonstrates:
```
Classes

Lists

Dictionaries

Functions

File handling

JSON encoding and decoding

Input validation

Error handling

Program organization across multiple files

Basic software design principles
```
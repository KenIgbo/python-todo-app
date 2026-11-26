import json

tasks = []
tasks_objects = []


class Task:
    def __init__(self, title, Id, completed):
        self.title = title
        self.Id = Id
        self.completed = completed


def update_next_ID(tasks_objects):
    next_ID = None

    if len(tasks_objects) == 0:
        next_ID = 1

    else:
        max_ID = tasks_objects[0].Id
        for i in range(len(tasks_objects)):
            if tasks_objects[i].Id > max_ID:
                max_ID = tasks_objects[i].Id
        next_ID = max_ID + 1

    return next_ID


def save_task(tasks_objects, file_name="tasks.json"):
    tasks_data = [task_object.__dict__ for task_object in tasks_objects]  # convert objects in tasks_objects to dictionaries

    with open(file_name, "w") as file:
        json.dump(tasks_data, file, indent=4)


def load_tasks(tasks_objects, file_name="tasks.json"):
    try:
        with open(file_name, "r") as file:
            tasks = json.load(file)

            tasks_objects.extend([Task(**task) for task in tasks])  # convert dictionaries in tasks back to objects

    except (FileNotFoundError, json.JSONDecodeError):
        tasks_objects.clear()

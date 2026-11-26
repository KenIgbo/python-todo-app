from todo.storage import save_task, update_next_ID, Task, tasks_objects

def add_task(tasks_objects):
    title = input("Enter Task title: ").strip()
    if title == "":
        print("Task title cannot be empty\n")
        return

    for task_object in tasks_objects:
        if task_object.title == title:
            print("Task with this title already exists\n")
            return

    new_task = Task(title, update_next_ID(tasks_objects), False)
    tasks_objects.append(new_task)

    save_task(tasks_objects)
    print(f"Task '{title}' added successfully\n")


def view_tasks(tasks_objects):
    status = None

    if len(tasks_objects) == 0:
        print("No tasks to display\n")
        return

    rows = [["ID", "Task", "Status"]]

    for task_object in tasks_objects:
        body = []
        if task_object.completed:
            status = "[✔]"
        else:
            status = "[x]"

        body.append(task_object.Id)
        body.append(task_object.title)
        body.append(status)

        rows.append(body)

    # 1. Find the maximum width needed for each column
    col_widths = [max(len(str(row[i])) for row in rows) for i in range(len(rows[0]))]

    # 2. Print each row using those widths (+3 adds extra spacing between columns)
    for row in rows:
        print("".join(f"{str(item):<{col_widths[i] + 3}}" for i, item in enumerate(row)))


def complete_task(tasks_objects):
    if len(tasks_objects) == 0:
        print("No tasks to complete\n")
        return

    cnt = 0
    for task_object in tasks_objects:
        if task_object.completed:
            cnt += 1

    if cnt == len(tasks_objects):
        print("All tasks completed\n")
        return

    try:
        iD = int(input("Enter task ID: ").strip())
    except ValueError:
        print("ID must be a number\n")
        return

    for task_object in tasks_objects:
        if task_object.Id == iD:
            if task_object.completed:
                print("Task already completed\n")
                return

            task_object.completed = True
            save_task(tasks_objects)

            print("Task marked completed\n")
            return

    print("ID not found\n")
    return


def rename_task(tasks_objects):
    if len(tasks_objects) == 0:
        print("No tasks to rename\n")
        return

    try:
        iD = int(input("Enter task ID: ").strip())

    except ValueError:
        print("ID must be a number\n")
        return

    for task_object in tasks_objects:
        if task_object.Id == iD:
            new_title = input("Enter new title: ").strip()

            if new_title == "":
                print("Task title cannot be empty\n")
                return

            elif new_title == task_object.title:
                print("Cannot rename with this title\n")
                return

            else:
                task_object.title = new_title
                save_task(tasks_objects)

                print(f"Task renamed to '{new_title}' successfully\n")
                return

    print("ID not found\n")
    return


def delete_task(tasks_objects):
    if len(tasks_objects) == 0:
        print("No tasks to delete!\n")
        return

    try:
        iD = int(input("Enter task ID: ").strip())

    except ValueError:
        print("ID must be a number\n")
        return

    for task_object in tasks_objects:
        if task_object.Id == iD:
            index = tasks_objects.index(task_object)
            del tasks_objects[index]

            save_task(tasks_objects)
            
            print("Task deleted successfully\n")
            return

    print("ID not found\n")
    return

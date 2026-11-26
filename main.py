from todo.storage import load_tasks, tasks_objects

from todo.task import add_task, view_tasks, complete_task, rename_task, delete_task

def menu():
    print()
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Rename Task")
    print("5. Delete Task")
    print("6. Exit")
    print()


def main():
    print(f'{"="*20} TODO LIST APP {"="*20}')

    load_tasks(tasks_objects)

    while True:
        menu()

        try:
            option = int(input("Select an option: ").strip())
            if option == 1:
                add_task(tasks_objects)

            elif option == 2:
                view_tasks(tasks_objects)

            elif option == 3:
                complete_task(tasks_objects)

            elif option == 4:
                rename_task(tasks_objects)

            elif option == 5:
                delete_task(tasks_objects)

            elif option == 6:
                quit()

            else:
                print("Unknown option! please select a number between 1 and 6")

        except ValueError:
            print("Option must be a number between 1 and 6")

if __name__ == "__main__":
    main()
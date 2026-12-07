import json  # to read and write the tasks.json file
import sys   # to read the command-line words (sys.argv) and to exit with a message

# sys.argv is the list of words typed in the terminal:
#   sys.argv[0] = "tracker.py"
#   sys.argv[1] = the command (add, list, delete, ...)
#   sys.argv[2] = the task title or the task number

# If the user typed no command at all, stop here.
if len(sys.argv) == 1:
    sys.exit("pls enter your command")

command = sys.argv[1]


# ---------------------------------------------------------------------
# ADD: add a new task to the list
# ---------------------------------------------------------------------
if command == "add":
    if len(sys.argv) == 3:
        print("adding:", sys.argv[2])

        # load the old tasks; if the file doesn't exist yet, start with an empty list
        try:
            with open("tasks.json", "r") as f:
                tasks = json.load(f)
        except FileNotFoundError:
            tasks = []

        # every new task starts as not done
        tasks.append({"title": sys.argv[2], "done": False})

        # save the whole list back to the file
        with open("tasks.json", "w") as f:
            json.dump(tasks, f)
    else:
        # the user typed "add" without a task title
        sys.exit(" please enter your task")


# ---------------------------------------------------------------------
# DELETE: remove a task by its number
# ---------------------------------------------------------------------
elif command == "delete":
    # load the tasks; if there is no file, there is nothing to delete
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)
    except FileNotFoundError:
        sys.exit("there is no tasks in the list")

    try:
        # the user typed "delete" without a number
        if len(sys.argv) == 2:
            sys.exit("enter the number of the task you want to delete")

        position = int(sys.argv[2]) - 1  # turn the user's number into a list position

        # the number is too small or bigger than the list
        if position < 0 or position >= len(tasks):
            sys.exit(f"there is no task to delete {sys.argv[2]}")

        tasks.pop(position)  # remove the task from the list
    except ValueError:
        # int() failed, so the user typed something that is not a number
        sys.exit("ERROR : enter only the task number")

    # save the list without the deleted task
    with open("tasks.json", "w") as f:
        json.dump(tasks, f)


# ---------------------------------------------------------------------
# LIST: print all tasks with their numbers (x beside done tasks)
# ---------------------------------------------------------------------
elif command == "list":
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)

            for i, task in enumerate(tasks, start=1):  # start=1 so numbering begins at 1
                mark = ""
                if task["done"]:  # if the task is done, put an x beside it
                    mark = "x"
                print(i, task["title"], mark)
    except FileNotFoundError:
        # no file yet = no tasks, so print nothing
        tasks = []


# ---------------------------------------------------------------------
# MARK-DONE: mark a task as finished by its number
# ---------------------------------------------------------------------
elif command == "mark-done":
    try:
        with open("tasks.json", "r") as f:  # load the tasks
            tasks = json.load(f)

            if len(sys.argv) == 2:
                sys.exit("enter the task number")  # the user typed "mark-done" without a number

            try:
                position = int(sys.argv[2]) - 1  # turn the user's number into a list position
            except ValueError:
                sys.exit("only integer number")  # the user typed something that is not a number

            # the number is too small or bigger than the list
            if position < 0 or position >= len(tasks):
                sys.exit(f"there is no task at {sys.argv[2]}")

            tasks[position]["done"] = True  # mark the task as done

        with open("tasks.json", "w") as f:  # save the whole list
            json.dump(tasks, f)

    except FileNotFoundError:  # if there is no file, show this message and exit
        sys.exit("there is no tasks in the list")


elif command == "update":
    # load the tasks; stop if there is no file
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)
    except FileNotFoundError:
        sys.exit("file not found")

    try:

        if len(sys.argv) == 2:
            sys.exit("enter the task number")

        position = int(sys.argv[2]) - 1  # turn the user's number into a list position
        if position < 0 or position >= len(tasks):

            sys.exit(f"there is no task at {sys.argv[2]}")
        
        tasks[position]["title"] = input("enter the new task name: ")  # ask for the new name
    except ValueError:

        sys.exit("ERROR : enter only the task number")
    with open("tasks.json", "w") as f:
        json.dump(tasks, f)


# ---------------------------------------------------------------------
# UNKNOWN: any other command
# ---------------------------------------------------------------------
else:
    print("unknown command")

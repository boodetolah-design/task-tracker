# Task tracker: a small command-line app that keeps tasks in tasks.json
#
# Commands:
#   python tracker.py add "buy milk"
#   python tracker.py update 1
#   python tracker.py delete 1
#   python tracker.py mark-in-progress 1
#   python tracker.py mark-done 1
#   python tracker.py list
#   python tracker.py list done        (or: todo, in-progress)
import json  # to read and write the tasks.json file
import sys  # to read the typed words (sys.argv) and to exit with a message
import datetime  # to get the current time

# the time right now, as text, because JSON cannot save a raw time
now = datetime.datetime.now().isoformat()

# stop if the user typed no command
if len(sys.argv) == 1:
    sys.exit("pls enter your command")

# sys.argv[0] = "tracker.py", sys.argv[1] = the command, sys.argv[2] = what comes after it
command = sys.argv[1]


# ---------------------------------------------------------------------
# ADD: add a new task
# ---------------------------------------------------------------------
if command == "add":
    if len(sys.argv) == 3:
        # load the tasks; if there is no file yet, start with an empty list
        try:
            with open("tasks.json", "r") as f:
                tasks = json.load(f)
        except FileNotFoundError:
            tasks = []

        # find the new id: 1 for the first task, otherwise the biggest id + 1
        if len(tasks) == 0:
            new_id = 1
        else:
            ids = []
            for task in tasks:
                ids.append(task["id"])
            new_id = max(ids) + 1

        # every new task starts as "todo"
        tasks.append({
            "id": new_id,
            "description": sys.argv[2],
            "status": "todo",
            "createdAt": now,
            "updatedAt": now,
        })

        # save the whole list
        with open("tasks.json", "w") as f:
            json.dump(tasks, f)
        print(f"Task added successfully (ID:{new_id})")
    else:
        # no task was typed, or the task was typed without quotes
        sys.exit('use: add "your task"')


# ---------------------------------------------------------------------
# DELETE: remove a task by its id
# ---------------------------------------------------------------------
elif command == "delete":
    # load the tasks; if there is no file, there is nothing to delete
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)
    except FileNotFoundError:
        sys.exit("there is no tasks in the list")

    try:
        found = False
        if len(sys.argv) == 2:
            sys.exit("enter the id of the task you want to delete")
        delete_id = int(sys.argv[2])

        # look for the task with this id and remove it
        for task in tasks:
            if delete_id == task["id"]:
                tasks.remove(task)
                found = True
                break

        # all tasks were checked and none matched
        if not found:
            sys.exit(f"there is no task to delete {sys.argv[2]}")
    except ValueError:
        # int() failed, so the id is not a number
        sys.exit("ERROR : enter only the task number")

    # save the list without the deleted task
    with open("tasks.json", "w") as f:
        json.dump(tasks, f)
        print("the task has been deleted.")


# ---------------------------------------------------------------------
# LIST: show all tasks, or only the tasks with one status
# ---------------------------------------------------------------------
elif command == "list":
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)

        # check the typed words once, before the loop
        if len(sys.argv) > 3:
            sys.exit("too many words")
        if len(sys.argv) > 2 and sys.argv[2] not in ["done", "in-progress", "todo"]:
            sys.exit("too many words")

        for task in tasks:
            if len(sys.argv) == 2:
                # only "list" was typed: show every task
                print(task["id"], task["description"], task["status"])
            elif sys.argv[2] == task["status"]:
                # a status was typed: show only the tasks that match it
                print(task["id"], task["description"], task["status"])
    except FileNotFoundError:
        # no file yet = no tasks, so print nothing
        tasks = []


# ---------------------------------------------------------------------
# MARK-DONE: set the status of a task to "done" by its id
# ---------------------------------------------------------------------
elif command == "mark-done":
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)

            if len(sys.argv) == 2:
                sys.exit("enter the task number")

            try:
                want_id = int(sys.argv[2])
            except ValueError:
                # int() failed, so the id is not a number
                sys.exit("only integer number")

            # look for the task with this id and change its status
            found = False
            for task in tasks:
                if want_id == task["id"]:
                    print(f"ID {task["id"]} has been marked Done")
                    task["status"] = "done"
                    task["updatedAt"] = now
                    found = True

            # all tasks were checked and none matched
            if not found:
                sys.exit("task not found")

        # save the whole list
        with open("tasks.json", "w") as f:
            json.dump(tasks, f)
    except FileNotFoundError:
        sys.exit("there is no tasks in the list")


# ---------------------------------------------------------------------
# MARK-IN-PROGRESS: set the status of a task to "in-progress" by its id
# ---------------------------------------------------------------------
elif command == "mark-in-progress":
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)

            if len(sys.argv) == 2:
                sys.exit("enter the task number")

            try:
                want_id = int(sys.argv[2])
            except ValueError:
                # int() failed, so the id is not a number
                sys.exit("only integer number")

            # look for the task with this id and change its status
            found = False
            for task in tasks:
                if want_id == task["id"]:
                    print(f"ID {task["id"]} has been marked in progress")
                    task["status"] = "in-progress"
                    task["updatedAt"] = now
                    found = True

            # all tasks were checked and none matched
            if not found:
                sys.exit("task not found")

        # save the whole list
        with open("tasks.json", "w") as f:
            json.dump(tasks, f)
    except FileNotFoundError:
        sys.exit("there is no tasks in the list")


# ---------------------------------------------------------------------
# UPDATE: change the description of a task by its id
# ---------------------------------------------------------------------
elif command == "update":
    found = False

    # load the tasks; stop if there is no file
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)
    except FileNotFoundError:
        sys.exit("file not found")

    try:
        if len(sys.argv) == 2:
            sys.exit("enter the task number")
        want_id = int(sys.argv[2])

        # look for the task with this id and ask for its new description
        for task in tasks:
            if want_id == task["id"]:
                task["description"] = input("enter you new task name: ")
                task["updatedAt"] = now
                found = True

        # all tasks were checked and none matched
        if not found:
            sys.exit(f"there is no task at {sys.argv[2]}")
    except ValueError:
        # int() failed, so the id is not a number
        sys.exit("ERROR : enter only the task number")

    # save the whole list
    with open("tasks.json", "w") as f:
        json.dump(tasks, f)


# ---------------------------------------------------------------------
# UNKNOWN: any other command
# ---------------------------------------------------------------------
else:
    print("unknown command")

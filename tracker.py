import json  # to read and write the tasks.json file
import sys   # to read the command-line words (sys.argv) and to exit with a message
import datetime
# sys.argv is the list of words typed in the terminal:
#   sys.argv[0] = "tracker.py"
#   sys.argv[1] = the command (add, list, delete, ...)
#   sys.argv[2] = the task title or the task number
# note = { id, description, status, createdAt, updatedAt }

# note fields:
#   id          = number
#   description = "what to do"
#   status      = (one of: todo , in-progress , done)
#   createdAt   = datetime.isoformat(date time that this was created)
#   updatedAt   = datetime.isoformat(date time that this was updated)
#ids never change  ; new id = biggest id + 1 the  empty list start with 1 


# If the user typed no command at all, stop here.
now=datetime.datetime.now().isoformat()
if len(sys.argv) == 1:
    sys.exit("pls enter your command")

command = sys.argv[1]


# ---------------------------------------------------------------------
# ADD: add a new task to the list
# ---------------------------------------------------------------------
if command == "add":
    if len(sys.argv) == 3:                                 
# 1. find the new id (your y.py code)
# 2. make the note with all five fields
# 3. add it to the list
# 4. save the whole list
# 5. print a message after the save
        try:
            with open("tasks.json", "r") as f:
                tasks = json.load(f)
        except FileNotFoundError:
            tasks = []
        if len(tasks)==0:
            new_id=1
        else:
            ids=[]
            for task in tasks:
                ids.append(task["id"])
            new_id=max(ids)+1
           
        tasks.append({"id":new_id , "description":sys.argv[2], "status": "todo" , "createdAt": now, "updatedAt":now })

        # save the whole list back to the file
        with open("tasks.json", "w") as f:
            json.dump(tasks, f)
        print(f"Task added successfully (ID:{new_id})")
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
        found=False
        if len(sys.argv) == 2:
            sys.exit("enter the id of the task you want to delete")
        delete_id=int(sys.argv[2])
        for task in tasks:
            if delete_id == task["id"]:
                tasks.remove(task)
                found=True
                break
        
        if not found:
             sys.exit(f"there is no task to delete {sys.argv[2]}")


    except ValueError:
        # int() failed, so the user typed something that is not a number
        sys.exit("ERROR : enter only the task number")

    # save the list without the deleted task
    with open("tasks.json", "w") as f:
        json.dump(tasks, f)
        print("the task has been deleted.")


# ---------------------------------------------------------------------
# LIST: print all tasks with their numbers (x beside done tasks)
# ---------------------------------------------------------------------
elif command == "list":
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)

            for  task in tasks : # start=1 so numbering begins at 1
                mark = "done" 
                x = ""
                if task["status"] == mark : # if the task is done, put an x beside 
                    x= "x"
                print(task["id"], task["description"], x)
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
                 want_id=int(sys.argv[2])
            except ValueError:
                sys.exit("only integer number")  # the user typed something that is not a number
             
            found=False
            for task in tasks:
                if want_id == task["id"]:
                        print(f"ID {task["id"]} has been marked Done")
                        task["status"] = "done"
                        task["updatedAt"]=now
                        found=True
                    
            if not found:
                sys.exit("task not found")

                

        with open("tasks.json", "w") as f:  # save the whole list
            json.dump(tasks, f)

    except FileNotFoundError:  # if there is no file, show this message and exit
        sys.exit("there is no tasks in the list")

elif command == "mark-in-progress":
    try:
        with open("tasks.json", "r") as f:  # load the tasks
            tasks = json.load(f)

            if len(sys.argv) == 2:
                sys.exit("enter the task number")  # the user typed "mark-done" without a number

            try:
                 want_id=int(sys.argv[2])
            except ValueError:
                sys.exit("only integer number")  # the user typed something that is not a number
             
            found=False
            for task in tasks:
                if want_id == task["id"]:
                        print(f"ID {task["id"]} has been marked in progress")
                        task["status"] = "in-progress"
                        task["updatedAt"]=now
                        found=True
                        print("the task has been marked in progress.")
                    
            if not found:
                sys.exit("task not found")

                

        with open("tasks.json", "w") as f:  # save the whole list
            json.dump(tasks, f)

    except FileNotFoundError:  # if there is no file, show this message and exit
        sys.exit("there is no tasks in the list")

elif command == "update":
    # load the tasks; stop if there is no file
    found=False
    
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)
    except FileNotFoundError:
        sys.exit("file not found")

    try:
        

        if len(sys.argv) == 2:
            sys.exit("enter the task number")
        want_id=int(sys.argv[2])
        for task in tasks:
            if want_id == task["id"]:
                task["description"]=input("enter you new task name: ")
                task["updatedAt"] = now
                found=True

        if not found:
            sys.exit(f"there is no task at {sys.argv[2]}")

    except ValueError:

        sys.exit("ERROR : enter only the task number")
    with open("tasks.json", "w") as f:
        json.dump(tasks, f)


# ---------------------------------------------------------------------
# UNKNOWN: any other command
# ---------------------------------------------------------------------
else:
    print("unknown command")

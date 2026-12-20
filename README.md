# Task Tracker

A small command-line app for keeping a to-do list. You add, update, delete and list tasks from the terminal, and mark them as in progress or done. Tasks are saved in a `tasks.json` file, which is created the first time you add a task.

It uses only Python's standard library, so there is nothing to install.

## Requirements

- Python 3

## Usage

```
python tracker.py add "buy milk"        # add a new task
python tracker.py update 1              # change the description of task 1
python tracker.py delete 1              # delete task 1
python tracker.py mark-in-progress 1    # set task 1 to in-progress
python tracker.py mark-done 1           # set task 1 to done
python tracker.py list                  # show all tasks
python tracker.py list done             # show only done tasks
python tracker.py list todo             # show only tasks not started yet
python tracker.py list in-progress      # show only tasks in progress
```

Put quotes around a task that has more than one word.

Example:

```
> python tracker.py add "buy milk"
Task added successfully (ID: 1)
> python tracker.py add "call mom"
Task added successfully (ID: 2)
> python tracker.py mark-done 1
Task marked as done (ID: 1)
> python tracker.py list
1 buy milk done
2 call mom todo
```

## How a task is stored

Each task in `tasks.json` has these fields:

| Field | Meaning |
|---|---|
| `id` | A number that never changes. A new task gets the biggest ID + 1. |
| `description` | What the task is |
| `status` | `todo`, `in-progress` or `done` |
| `createdAt` | When the task was added |
| `updatedAt` | When the task was last changed |

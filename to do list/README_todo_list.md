# Task 1 - To-Do List

## Goal
Build a program where users can add tasks (e.g. "Finish Python assignment") to a list and view them.

## Key Skill
Lists - using append() to add items and a loop to print them.

## Why it matters
This teaches how to store multiple items in a single variable, which is the foundation of how databases work.

## How it works
- The program shows a menu with 3 options: add a task, show tasks, exit
- Tasks are stored in a list called `my_tasks`
- Adding a task uses `my_tasks.append(task)`
- Viewing tasks loops through the list with `enumerate()` so each task gets a number

## How to run
```
python todo_list.py
```

## Example
```
1. Add task
2. Show tasks
3. Exit
What do you want to do? 1
What's the task? Finish Python assignment
Finish Python assignment added to the list
```

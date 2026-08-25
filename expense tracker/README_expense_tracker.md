# Task 2 - Expense Tracker

## Goal
Create a script where users enter an expense amount (e.g. 100, 50, 20). The program adds them up and displays the total spent.

## Key Skill
Math operations and the accumulator pattern (`total = total + new_expense`).

## Why it matters
This is essential for understanding data processing and calculations in backend logic.

## How it works
- The program keeps asking for expense amounts until the user types "quit"
- Each amount gets added to a running `total` variable
- Invalid input (non-numbers) is caught with try/except so the program doesn't crash
- Negative numbers are rejected
- At the end it prints how many expenses were entered and the total spent

## How to run
```
python expense_tracker.py
```

## Example
```
Enter expense: 100
Total so far: 100.0
Enter expense: 50
Total so far: 150.0
Enter expense: quit

Done.
Expenses entered: 2
Total spent: 150.0
```

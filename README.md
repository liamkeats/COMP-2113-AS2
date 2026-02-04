COMP 2113 - Assignment 2
Author: Liam Keats
Date: 2026-02-04

FILES
- priority_queue.py
  Contains the ArrayPriorityQueue class implemented using a NumPy array as a
  fixed-length backing array (starting capacity 5). When the queue grows past
  the current capacity, the backing array doubles and prints a [RESIZE] message.

- main.py
  Single entry point for running the program. Lets you choose between:
    (1) Premade tests
    (2) Interactive mode

REQUIREMENTS
- Python 3.x
- NumPy (install once):
    pip install numpy

HOW TO RUN (TERMINAL)
From the folder containing main.py and priority_queue.py:

    python main.py

Then choose:
- 1 to run premade tests
- 2 to use interactive mode

WHAT THE DATA STRUCTURE SUPPORTS
Priority Queue:
- enqueue(value, priority): Adds an item to the queue.
- peek_highest(): Views (does not remove) the highest priority item.
- dequeue_highest(): Removes and returns the highest priority item.
  NOTE: Higher number = higher priority. If priorities tie, the earliest
  inserted item wins.

Insert/Remove Anywhere:
- add_at(index, value, priority): Inserts at a specific index (0..size).
- remove_at(index): Removes at a specific index (0..size-1).

Stack Behavior:
- push(value, priority=0): Adds to the end (like stack push).
- pop(): Removes from the end (like stack pop).

INTERACTIVE MODE COMMANDS
Type 'help' inside interactive mode to see commands.
Examples:
    enqueue apple 5
    enqueue "hello world" 3
    peek_highest
    dequeue_highest
    add_at 1 grape 7
    remove_at 0
    push last
    pop
    show
    info
    clear
    quit

NOTES FOR THE MARKER
- The backing store is a NumPy array (dtype=object) starting at capacity 5.
- When capacity increases, the program prints:
    [RESIZE] Backing array doubled. New capacity: <new_capacity>
- Premade tests are inside main.py (option 1) and include edge cases:
  empty operations, invalid indices, resizing, and tie priorities.

#########################
# Course: COMP 2113 WI01, 2026
# Assignment: Assignment 2
# Author: Liam Keats
# Student ID: 0307334k
# email address: 0307334k@acadiau.ca
# Date: 2026-02-04
# I certify that this code is my own.
# I have not broken any rules concerning Academic Dishonesty.
#########################

"""
priority_queue.py

array backed prio queue with numpy array as the backing store.
- starts at 5 cap
- doubles the cpa when needed and prints message
- supports remove/add at any index
- has prio deque (using highest prio)
- supports stack with pushes and pops
"""

from dataclasses import dataclass
from typing import Any, List
import numpy as np


@dataclass
class PQEntry:
    priority: int
    value: Any

    def __repr__(self) -> str:
        return f"PQEntry(priority={self.priority}, value={self.value!r})"


class ArrayPriorityQueue:
    def __init__(self, initial_capacity: int = 5):
        if initial_capacity <= 0:
            raise ValueError("initial_capacity must be positive")

        self._capacity = initial_capacity
        self._data = np.empty(self._capacity, dtype=object)
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def capacity(self) -> int:
        return self._capacity

    def clear(self) -> None:
        #remove all items keep cap size 
        for i in range(self._size):
            self._data[i] = None
        self._size = 0

    def _grow_if_needed(self, needed_size: int) -> None:
        if needed_size <= self._capacity:
            return

        new_capacity = self._capacity
        while new_capacity < needed_size:
            new_capacity *= 2

        new_data = np.empty(new_capacity, dtype=object)
        for i in range(self._size):
            new_data[i] = self._data[i]

        self._data = new_data
        self._capacity = new_capacity
        print(f"[RESIZE] Backing array doubled. New capacity: {self._capacity}")

    def _check_insert_index(self, index: int) -> None:
        if index < 0 or index > self._size:
            raise IndexError("insert index out of range")

    def _check_remove_index(self, index: int) -> None:
        if index < 0 or index >= self._size:
            raise IndexError("remove index out of range")

    def to_list(self) -> List[PQEntry]:
        return [self._data[i] for i in range(self._size)]

    def add_at(self, index: int, value: Any, priority: int) -> None:
        #insert at the index 0..size
        self._check_insert_index(index)
        self._grow_if_needed(self._size + 1)

        for i in range(self._size, index, -1):
            self._data[i] = self._data[i - 1]

        self._data[index] = PQEntry(priority, value)
        self._size += 1

    def remove_at(self, index: int) -> PQEntry:
        #remove and return 0.. size-1
        if self.is_empty():
            raise IndexError("cannot remove from empty queue")

        self._check_remove_index(index)
        removed = self._data[index]

        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]

        self._data[self._size - 1] = None
        self._size -= 1
        return removed

    def enqueue(self, value: Any, priority: int) -> None:
        #add item to end. prio dequed when adding
        self.add_at(self._size, value, priority)

    def peek_highest(self) -> PQEntry:
        #return highest prio withoput removing
        if self.is_empty():
            raise IndexError("cannot peek from empty queue")

        best = self._data[0]
        for i in range(1, self._size):
            if self._data[i].priority > best.priority:
                best = self._data[i]
        return best

    def dequeue_highest(self) -> PQEntry:
        #remove and reuturn highest prio. tie goes to earliest
        if self.is_empty():
            raise IndexError("cannot dequeue from empty queue")

        best_index = 0
        best = self._data[0]
        for i in range(1, self._size):
            if self._data[i].priority > best.priority:
                best = self._data[i]
                best_index = i

        return self.remove_at(best_index)

    def push(self, value: Any, priority: int = 0) -> None:
        #stack push append to end
        self.add_at(self._size, value, priority)

    def pop(self) -> PQEntry:
        #stack pop remove from end
        if self.is_empty():
            raise IndexError("cannot pop from empty stack")
        return self.remove_at(self._size - 1)

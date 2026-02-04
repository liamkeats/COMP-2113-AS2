# Testing Examples (Interactive Mode)

These are example interactive sessions you can run using:

```bash
python main.py
```

Then choose option **2) Interactive mode**.

Notes:
- Output lines that begin with `PQEntry(...)` are returned objects printed by the program.
- If you see `[RESIZE] ...` it means the backing NumPy array doubled in size (as required).


## Example 1: Basic enqueue and priority behavior

**Goal:** Confirm that `peek_highest` and `dequeue_highest` return the highest priority item.

Input:
```text
> enqueue low 1
> enqueue high 10
> enqueue mid 5
> peek_highest
> dequeue_highest
> dequeue_highest
> dequeue_highest
> info
```

Expected output (example):
```text
OK
OK
OK
PQEntry(priority=10, value='high')
PQEntry(priority=10, value='high')
PQEntry(priority=5, value='mid')
PQEntry(priority=1, value='low')
size=0 capacity=5 empty=True
```


## Example 2: Insert and remove anywhere

**Goal:** Confirm that add/remove at specific indexes works, and shifting is correct.

Input:
```text
> add_at 0 front 1
> add_at 1 end 2
> add_at 1 middle 3
> show
> remove_at 1
> show
```

Expected output (example):
```text
OK
OK
OK
[PQEntry(priority=1, value='front'), PQEntry(priority=3, value='middle'), PQEntry(priority=2, value='end')]
PQEntry(priority=3, value='middle')
[PQEntry(priority=1, value='front'), PQEntry(priority=2, value='end')]
```


## Example 3: Stack behavior (push/pop)

**Goal:** Confirm LIFO behavior.

Input:
```text
> push a
> push b
> push c
> pop
> pop
> show
```

Expected output (example):
```text
OK
OK
OK
PQEntry(priority=0, value='c')
PQEntry(priority=0, value='b')
[PQEntry(priority=0, value='a')]
```


## Example 4: Resizing (capacity doubling)

**Goal:** Trigger a resize by inserting 6 items (starting capacity is 5).

Input:
```text
> enqueue v0 0
> enqueue v1 1
> enqueue v2 2
> enqueue v3 3
> enqueue v4 4
> enqueue v5 5
> info
```

Expected output (example):
```text
OK
OK
OK
OK
OK
[RESIZE] Backing array doubled. New capacity: 10
OK
size=6 capacity=10 empty=False
```


## Example 5: Error handling (fails gracefully)

**Goal:** Confirm the program prints helpful errors for invalid operations.

Input:
```text
> pop
> remove_at 0
> enqueue ok 1
> add_at 5 bad 1
> enqueue "hello world" 3
> show
```

Expected output (example):
```text
Error: cannot pop from empty stack
Error: cannot remove from empty queue
OK
Error: insert index out of range
OK
[PQEntry(priority=1, value='ok'), PQEntry(priority=3, value='hello world')]
```


## Example 6: Clear and reuse

**Goal:** Clear the queue and confirm it is empty, then reuse it.

Input:
```text
> enqueue x 2
> enqueue y 9
> info
> clear
> info
> enqueue z 1
> show
```

Expected output (example):
```text
OK
OK
size=2 capacity=5 empty=False
OK
size=0 capacity=5 empty=True
OK
[PQEntry(priority=1, value='z')]
```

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
main.py

Single entry point. Run from terminal:
    python main.py

Options:
1) Run premade tests
2) Interactive mode
"""

from priority_queue import ArrayPriorityQueue
import shlex
import difflib


VALID_COMMANDS = [
    "enqueue",
    "dequeue_highest",
    "peek_highest",
    "add_at",
    "remove_at",
    "push",
    "pop",
    "show",
    "info",
    "clear",
    "help",
    "quit",
    "exit",
]


def _suggest_command(cmd: str) -> str:
    matches = difflib.get_close_matches(cmd, VALID_COMMANDS, n=1, cutoff=0.6)
    if matches:
        return f"Did you mean '{matches[0]}'?"
    return ""


def _require_len(parts, n, usage):
    if len(parts) != n:
        raise ValueError(f"Usage: {usage}")


def _require_len_one_of(parts, allowed, usage):
    if len(parts) not in allowed:
        raise ValueError(f"Usage: {usage}")


def _expect_index_error(fn) -> None:
    try:
        fn()
        raise AssertionError("Expected IndexError but no error was raised.")
    except IndexError:
        return


def run_premade_tests() -> None:
    print("\nRunning premade tests...\n")

    print("Test 1: priority ordering")
    pq = ArrayPriorityQueue()
    pq.enqueue("low", 1)
    pq.enqueue("high", 10)
    pq.enqueue("mid", 5)
    assert pq.dequeue_highest().value == "high"
    assert pq.dequeue_highest().value == "mid"
    assert pq.dequeue_highest().value == "low"
    assert pq.is_empty()

    print("Test 2: tie priority keeps earliest")
    pq = ArrayPriorityQueue()
    pq.enqueue("a", 5)
    pq.enqueue("b", 5)
    assert pq.dequeue_highest().value == "a"
    assert pq.dequeue_highest().value == "b"

    print("Test 3: add_at and remove_at anywhere (and shifting)")
    pq = ArrayPriorityQueue()
    pq.add_at(0, "front", 1)      # [front]
    pq.add_at(1, "end", 2)        # [front, end]
    pq.add_at(1, "middle", 3)     # [front, middle, end]
    removed = pq.remove_at(1)     # remove middle
    assert removed.value == "middle"
    assert [e.value for e in pq.to_list()] == ["front", "end"]

    print("Test 4: stack push/pop")
    pq = ArrayPriorityQueue()
    pq.push("x")
    pq.push("y")
    pq.push("z")
    assert pq.pop().value == "z"
    assert pq.pop().value == "y"
    assert pq.pop().value == "x"
    assert pq.is_empty()

    print("Test 5: backing array resize prints message")
    pq = ArrayPriorityQueue(5)
    for i in range(6):
        pq.enqueue(i, i)
    assert pq.capacity() >= 10
    assert len(pq) == 6

    print("Test 6: error handling (empty operations)")
    pq = ArrayPriorityQueue()
    _expect_index_error(lambda: pq.pop())
    _expect_index_error(lambda: pq.dequeue_highest())
    _expect_index_error(lambda: pq.peek_highest())
    _expect_index_error(lambda: pq.remove_at(0))
    print("  Passed: empty-operation errors raised IndexError")

    print("Test 7: error handling (invalid indices)")
    pq = ArrayPriorityQueue()
    pq.enqueue("ok", 1)
    _expect_index_error(lambda: pq.add_at(5, "bad", 1))
    _expect_index_error(lambda: pq.remove_at(2))
    print("  Passed: invalid-index errors raised IndexError")

    print("\nAll premade tests passed.\n")


def print_help() -> None:
    print("\nCommands:")
    print(" enqueue <value> <priority>")
    print(" dequeue_highest")
    print(" peek_highest")
    print(" add_at <index> <value> <priority>")
    print(" remove_at <index>")
    print(" push <value> [priority]")
    print(" pop")
    print(" show")
    print(" info")
    print(" clear")
    print(" help")
    print(" quit\n")
    print("Notes:")
    print(" - You can use quotes for multi-word values, example:")
    print('   enqueue "hello world" 3')
    print(" - Priorities are integers (higher number means higher priority)\n")


def interactive_mode() -> None:
    pq = ArrayPriorityQueue()
    print("\nInteractive Priority Queue Mode")
    print("Type 'help' to see commands.\n")

    while True:
        raw = input("> ").strip()
        if raw == "":
            continue

        #usse shlex so quoted strings work
        try:
            parts = shlex.split(raw)
        except ValueError:
            print("Error: could not parse input. Check your quotes.")
            continue

        cmd = parts[0].lower()

        if cmd in ("quit", "exit"):
            print("Exiting interactive mode.\n")
            break

        if cmd == "help":
            print_help()
            continue

        if cmd not in VALID_COMMANDS:
            hint = _suggest_command(cmd)
            if hint:
                print(f"Unknown command. {hint} Type 'help'.")
            else:
                print("Unknown command. Type 'help'.")
            continue

        try:
            if cmd == "enqueue":
                _require_len(parts, 3, "enqueue <value> <priority>")
                value = parts[1]
                priority = int(parts[2])
                pq.enqueue(value, priority)
                print("OK")

            elif cmd == "dequeue_highest":
                _require_len(parts, 1, "dequeue_highest")
                print(pq.dequeue_highest())

            elif cmd == "peek_highest":
                _require_len(parts, 1, "peek_highest")
                print(pq.peek_highest())

            elif cmd == "add_at":
                _require_len(parts, 4, "add_at <index> <value> <priority>")
                index = int(parts[1])
                value = parts[2]
                priority = int(parts[3])
                pq.add_at(index, value, priority)
                print("OK")

            elif cmd == "remove_at":
                _require_len(parts, 2, "remove_at <index>")
                index = int(parts[1])
                print(pq.remove_at(index))

            elif cmd == "push":
                _require_len_one_of(parts, (2, 3), "push <value> [priority]")
                value = parts[1]
                priority = int(parts[2]) if len(parts) == 3 else 0
                pq.push(value, priority)
                print("OK")

            elif cmd == "pop":
                _require_len(parts, 1, "pop")
                print(pq.pop())

            elif cmd == "show":
                _require_len(parts, 1, "show")
                print(pq.to_list())

            elif cmd == "info":
                _require_len(parts, 1, "info")
                print(f"size={len(pq)} capacity={pq.capacity()} empty={pq.is_empty()}")

            elif cmd == "clear":
                _require_len(parts, 1, "clear")
                pq.clear()
                print("OK")

            else:
                print("Unknown command. Type 'help'.")

        except ValueError as e:
            print(f"Error: {e}")
        except IndexError as e:
            print(f"Error: {e}")


def main() -> None:
    while True:
        print("Priority Queue Program")
        print("1) Run premade tests")
        print("2) Interactive mode")
        print("0) Quit")

        choice = input("> ").strip()

        if choice == "1":
            run_premade_tests()
        elif choice == "2":
            interactive_mode()
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()

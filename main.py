
from operations import OPERATIONS
from history import add_entry, show_history, clear_history

H  = "\u2550"
V  = "\u2551"
TL = "\u2554"
TR = "\u2557"
BL = "\u255A"
BR = "\u255D"


def print_banner():
    title = "   Simple Calculator - Made by Akshay   "
    w = len(title)
    print(TL + H * w + TR)
    print(V  + title + V)
    print(BL + H * w + BR)
    print("  Commands: 'h' = history  |  'c' = clear  |  'q' = quit\n")


def get_number(prompt):
    while True:
        value = input(prompt).strip().lower()
        if value in ('q', 'h', 'c'):
            return value             # ← returns command as string
        try:
            return float(value)
        except ValueError:
            print(f"  X '{value}' is not a valid number. Try again.")


def get_operator():
    while True:
        op = input("Enter operator (+ - * /): ").strip()
        if op in OPERATIONS:
            return op
        print(f"  X '{op}' is not valid. Choose from: + - * /")


def handle_command(cmd):
    if cmd == 'q':
        return False
    if cmd == 'h':
        show_history()
    if cmd == 'c':
        clear_history()
    return True


def main():
    print_banner()

    while True:
        num1 = get_number("Enter first number : ")
        if isinstance(num1, str):         # ← it's h/c/q, not a number
            if not handle_command(num1): break
            continue

        op = get_operator()

        num2 = get_number("Enter second number: ")
        if isinstance(num2, str):
            if not handle_command(num2): break
            continue

        try:
            result = OPERATIONS[op](num1, num2)
            print(f"\n  √ {num1} {op} {num2} = {result}\n")
            add_entry(num1, op, num2, result)
        except ValueError as e:
            print(f"\n  X Error: {e}\n")

    print("\nGoodbye! Your history is saved in history.log")


if __name__ == "__main__":
    main()
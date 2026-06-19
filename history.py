# Calculation history edhar se le lo bro, 

LOG_FILE = "history.log"
_history = []           


def add_entry(num1, op, num2, result):
    """Save one calculation to memory and to the log file."""
    entry = f"{num1} {op} {num2} = {result}"
    _history.append(entry)

    with open(LOG_FILE, "a") as f:   # "a" = append, never overwrites
        f.write(entry + "\n")


def show_history():
    """Print all calculations from this session."""
    if not _history:
        print("  No history yet.\n")
        return
    print("\n  ── Calculation History ──")
    for i, entry in enumerate(_history, start=1):
        print(f"  {i}. {entry}")
    print()


def clear_history():
    """Clear memory history and wipe the log file."""
    _history.clear()
    open(LOG_FILE, "w").close()      
    
    print("  ✓ History cleared.\n")
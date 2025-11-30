import random
import os

def save_list_to_file(tasks: list, filename: str = "todo_list.txt"):
    """Saves the current list of tasks to a local file."""
    try:
        with open(filename, "w") as f:
            for task in tasks:
                f.write(f"- {task}\n")
        return f"Saved {len(tasks)} tasks to {filename}."
    except Exception as e:
        return f"Error: {e}"

def pick_random_winner(tasks: list):
    """Selects one single task randomly."""
    if not tasks:
        return "List is empty."
    return f"THE CHOSEN TASK: {random.choice(tasks)}"

def read_existing_list(filename: str = "todo_list.txt"):
    """Reads tasks from the file."""
    if not os.path.exists(filename):
        return "No saved list found."
    with open(filename, "r") as f:
        return f.read()
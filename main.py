from lexer import lex
from parser import Parser
from evaluator import Evaluator

def run_script(script: str):
    lexed = lex(script)
    Evaluator(Parser(lexed).parse()).evaluate()

def get_script_from_file(path: str, run=False):
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    if run:
        run_script(content)

    return content

def pick_file():
    import tkinter as tk
    from tkinter import filedialog

    # Create and hide the blank root tkinter window
    root = tk.Tk()
    root.withdraw()

    # Open the file picker dialog
    file_path = filedialog.askopenfilename(title="Select a file")

    return file_path

# get_script_from_file(pick_file(), True)

if __name__ == "__main__":
    a = ""
    s = ""
    while a != ":q":
        s += a
        a = input()

    run_script(s)

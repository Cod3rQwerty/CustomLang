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

if __name__ == "__main__":
    while True:
        c = int(input("Would you like to exit (0) pick a file (1) or code in the terminal (2) ?: "))

        if c == 0:
            print("Exiting")
            break
        elif c == 1:
            c = input("Please type path of script (type nothing for file picker): ")
            if c:
                get_script_from_file(c, run = True)
            else:
                get_script_from_file(pick_file(), run = True)
        elif c == 2:
            a = ""
            s = ""
            while a != ":q":
                s += a
                a = input()

            run_script(s)
        else:
            print("Please type 0, 1 or 2")
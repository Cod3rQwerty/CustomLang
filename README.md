# CustomLang

A simple programming language I made for fun using Python. Features variables, loops, conditionals, functions, etc

## How it Works

The program has 3 main stages:

**1. The Lexer:** This converts the input text to a list of tokens, eg,
```[FUNCTION:print, OPEN_PAREN, STRING:hello world!, CLOSE_PAREN]```

**2. The Parser:** The parser converts the list of tokens into nodes in an Abstract Syntax Tree (AST). For the above, it would look something like:
```[FunctionCallNode("print", StringNode("Hello World!"))]```

**3. The Evaluator:** The evaluator then goes through this AST and runs each of the Nodes.

## Screenshot

<img width="696" height="441" alt="image" src="https://github.com/user-attachments/assets/11ddebc8-c651-4d9e-9361-bbbe0742482c" />

## Docs and Example Scripts

For language docs check out [docs/docs.md](https://github.com/Cod3rQwerty/CustomLang/blob/main/docs/docs.md)

For example scripts check out [examples/](https://github.com/Cod3rQwerty/CustomLang/blob/main/examples/)

## Getting Started

### Dependencies

* OS: Windows

### How to Run

* Download the .exe from the newest release
* Run the .exe, it will ask you to run a script on your computer or type a script in the command line, or exit the program
  - If you choose to run a script on your computer (preferably .cl ending) you can either type the **absolute** path to the script, or open a Tkinter file dialog for it

## License

This project is licensed under the MIT License - see the LICENSE.md file for details

[_Made for Hack Club Crossroads_](https://crossroads.hackclub.com)

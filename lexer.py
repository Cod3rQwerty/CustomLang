import string
from typing import Any

class Token:
    def __init__(self, token_type: str, value: Any = None) -> None:
        self.token_type = token_type
        self.value = value

    def __repr__(self) -> str:
        return f"{self.token_type}{":" if self.value else ""}{self.value if self.value else ""}"

def lex(source: str) -> list[Token]:

    def tokenise_characters(chars: str) -> Token:
        """
        Takes in a string of characters read by the lexer and tries to convert them into a token, eg.
        abc -> "VARIABLE"
        123 -> "NUMBER"
        etc
        """
        try:
            value = float(chars)
            return Token("NUMBER", value)
        except ValueError:
            pass

        if chars == "print":
            return Token("FUNCTION", "print")

        if chars == "input":
            return Token("FUNCTION", "input")
        
        if chars == "if":
            return Token("IF")
        if chars == "elif":
            return Token("ELIF")
        if chars == "else":
            return Token("ELSE")
        
        return Token("VARIABLE", chars)

    def flush_read_chars() -> None:
        nonlocal read_chars
        if read_chars:
            lexed.append(tokenise_characters(read_chars))
            read_chars = ""

    lexed: list[Token] = []

    in_string = False
    previous_was_equals = False
    read_chars = ""

    for char in source.strip(" "):
        if in_string:
            if char == '"':
                in_string = False
                lexed.append(Token("STRING", read_chars))
                read_chars = ""
            else:
                read_chars += char

            continue

        if char in string.whitespace:
            flush_read_chars()
            continue

        if char == ";":
            flush_read_chars()
            lexed.append(Token("SEMICOLON"))
            continue
        
        if char == '"':
            in_string = True
            continue
        
        if char == "=":
            flush_read_chars()

            if previous_was_equals:
                lexed.pop() # Remove added Token("ASSIGNMENT")
                lexed.append(Token("IS_EQUAL"))
                previous_was_equals = False
            else:
                previous_was_equals = True
                lexed.append(Token("ASSIGNMENT"))

            continue
        else:
            previous_was_equals = False

        if char in [">", "<"]:
            flush_read_chars()

            if previous_was_equals:
                lexed.pop() # Remove added Token("ASSIGNMENT")

                if char == ">":
                    lexed.append(Token("IS_EQ_OR_GREATER"))
                if char == "<":
                    lexed.append(Token("IS_EQ_OR_LESSER"))

                previous_was_equals = False
            else:
                if char == ">":
                    lexed.append(Token("IS_GREATER"))
                if char == "<":
                    lexed.append(Token("IS_LESSER"))

            continue        


        if char in ["+", "-", "/", "*", "^"]:
            flush_read_chars()

            match char:
                case "+":
                    lexed.append(Token("PLUS"))
                case "-":
                    lexed.append(Token("SUBTRACT"))
                case "/":
                    lexed.append(Token("DIVIDE"))
                case "*":
                    lexed.append(Token("MULTIPLY"))
                case "^":
                    lexed.append(Token("POWER"))
                case "%":
                    lexed.append(Token("MOD")) 

            continue

        if char == "(":
            flush_read_chars()
            lexed.append(Token("BEGIN_PAREN"))
            continue
        if char == ")":
            flush_read_chars()
            lexed.append(Token("END_PAREN"))
            continue

        if char == "{":
            flush_read_chars()
            lexed.append(Token("BEGIN_CPAREN"))
            continue
        if char == "}":
            flush_read_chars()
            lexed.append(Token("END_CPAREN"))
            continue
        
        read_chars += char

    flush_read_chars()

    return lexed

if __name__ == '__main__':
    a = 'num1 = input();' \
    '    if (num1 == "hi") {' \
    '       print("hi");' \
    '    }' \
    '    else {' \
    '       print("not hi");' \
    '    }'

    lexed = lex(a)

    print(lexed)
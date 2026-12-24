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
        
        if chars == "if":
            return Token("IF")
        if chars == "elif":
            return Token("ELIF")
        if chars == "else":
            return Token("ELSE")

        if chars == "while":
            return Token("WHILE")

        if chars == "def":
            return Token("DEF")

        if chars == "return":
            return Token("RETURN")

        if chars == "=": return Token("ASSIGNMENT")

        if chars == "==": return Token("IS_EQUAL")
        if chars == "!=": return Token("IS_NOT_EQUAL")
        if chars == ">=": return Token("GREATER_THAN_OR_EQUAL")
        if chars == "<=": return Token("LESS_THAN_OR_EQUAL")
        if chars == "<": return Token("LESS_THAN")
        if chars == ">": return Token("GREATER_THAN")
        
        
        return Token("VARIABLE", chars)

    def flush_read_chars() -> None:
        nonlocal read_chars
        if read_chars:
            lexed.append(tokenise_characters(read_chars))
            read_chars = ""

    lexed: list[Token] = []

    in_string = False
    in_comment = False
    read_chars = ""

    for idx, char in enumerate(source.strip(" ")):
        if in_string:
            if char == '"':
                in_string = False
                lexed.append(Token("STRING", read_chars))
                read_chars = ""
            else:
                read_chars += char

            continue
        if in_comment:
            if char == "#":
                in_comment = False
            continue

        if char in string.whitespace:
            flush_read_chars()
            continue

        if char == ";":
            flush_read_chars()
            lexed.append(Token("SEMICOLON"))
            continue

        if char == ",":
            flush_read_chars()
            lexed.append(Token("COMMA"))
            continue
        
        if char == '"':
            in_string = True
            continue  

        if char == "#":
            flush_read_chars()
            in_comment = True
            continue

        if char in ["+", "-", "/", "*", "^", "%"]:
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
            if lexed[-1].token_type == "VARIABLE":
                lexed[-1].token_type = "FUNCTION"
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
    a = 'num = 1;' \
    'num == 1;' \
    'num != 1;' \
    'num >= 1;' \
    'num <= 1;' \
    'num > 1;' \
    'num < 1;' \
    ''

    a = 'def func(a, b) {' \
    'print(a);' \
    'print(b);' \
    '' \
    'return a + b;' \
    '};' \
    'if (inf) {func(2, 5);};'

    lexed = lex(a)

    print(lexed)
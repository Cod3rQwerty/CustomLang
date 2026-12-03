import string

class Token:
    def __init__(self, token_type: str, value) -> None:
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
            lexed.append(Token("SEMICOLON", None))
            continue
        
        if char == '"':
            in_string = True
            continue
        
        if char == "=":
            flush_read_chars()

            if previous_was_equals:
                lexed.pop() # Remove added Token("ASSIGNMENT")
                lexed.append(Token("IS_EQUAL", None))
                previous_was_equals = False
            else:
                previous_was_equals = True
                lexed.append(Token("ASSIGNMENT", None))

            continue
        else:
            previous_was_equals = False

        if char in [">", "<"]:
            flush_read_chars()

            if previous_was_equals:
                lexed.pop() # Remove added Token("ASSIGNMENT")

                if char == ">":
                    lexed.append(Token("IS_EQ_OR_GREATER", None))
                if char == "<":
                    lexed.append(Token("IS_EQ_OR_LESSER", None))

                previous_was_equals = False
            else:
                if char == ">":
                    lexed.append(Token("IS_GREATER", None))
                if char == "<":
                    lexed.append(Token("IS_LESSER", None))

            continue        


        if char in ["+", "-", "/", "*"]:
            flush_read_chars()

            match char:
                case "+":
                    lexed.append(Token("PLUS", None))
                case "-":
                    lexed.append(Token("SUBTRACT", None))
                case "/":
                    lexed.append(Token("DIVIDE", None))
                case "*":
                    lexed.append(Token("MULTIPLY", None))   

            continue

        if char == "(":
            flush_read_chars()
            lexed.append(Token("BEGIN_PAREN", None))
            continue
        if char == ")":
            flush_read_chars()
            lexed.append(Token("END_PAREN", None))
            continue

        read_chars += char

    flush_read_chars()

    return lexed

if __name__ == '__main__':
    a = 'num1 = 1 * 2.0;' \
    '    num2 = 1 + 1;' \
    '    isequal = num1 == num2;' \
    '    print(isequal);'

    lexed = lex(a)

 
from dataclasses import dataclass
from typing import Any

from lexer import Token, lex
import nodes


class Parser:
    def __init__(self, tokens: list[Token]) -> None:
        self.tokens = tokens
        self.pos = 0

    def get_current(self) -> Token | None:
        if self.pos >= len(self.tokens):
            return None
        else:
            return self.tokens[self.pos]

    def expect(self, *expected_types: str):
        curr = self.get_current()
        if curr == None or curr.token_type not in expected_types:

            if expected_types == ("SEMICOLON",) and not curr:
                # Add semicolon at end of file if missing
                return Token("SEMICOLON", None)
            
            raise SyntaxError(f"Expected {expected_types}, got {curr}")
        self.pos += 1
        return curr

    def parse_token(self, tok: Token):
        if tok.token_type == "NUMBER":
            return nodes.NumberNode(tok.value)
        elif tok.token_type == "VARIABLE":
            return nodes.VarNode(tok.value)
        elif tok.token_type == "STRING":
            return nodes.StrNode(tok.value)
        else:
            raise ValueError(f"Token: {tok} unable to be parsed!")

    def parse_expr(self):
        val1 = self.expect("NUMBER", "VARIABLE", "STRING")
        if self.get_current().token_type == "SEMICOLON": # type: ignore
            return self.parse_token(val1)
        if self.get_current().token_type == "END_PAREN": # type: ignore
            return self.parse_token(val1)
        
        op = self.expect("PLUS", "SUBTRACT", "DIVIDE", "MULTIPLY", "IS_EQUAL")
        val2 = self.expect("NUMBER", "VARIABLE")
        return nodes.BinOpNode(self.parse_token(val1), op.token_type, self.parse_token(val2))

    def parse_statement(self):
        # handle VAR = expr;
        curr = self.get_current()
        if not curr:
            raise ValueError("No curr")
        if curr.token_type == "VARIABLE":
            name = curr.value
            self.expect("VARIABLE")
            self.expect("ASSIGNMENT")
            value = self.parse_expr()
            self.expect("SEMICOLON")
            return nodes.AssignNode(name, value)
        if curr.token_type == "FUNCTION" and curr.value == "print":
            self.expect("FUNCTION")
            self.expect("BEGIN_PAREN")
            content = self.parse_expr()
            self.expect("END_PAREN")
            self.expect("SEMICOLON")
            return nodes.PrintNode(content)

    def parse(self) -> list[Any]:
        statements = []
        while self.get_current() is not None:
            statements.append(self.parse_statement())
        return statements

if __name__ == '__main__':
    a = 'num1 = 1 * 2.0;' \
    '    num2 = "hi";' \
    '    isequal = num1 == num2;' \
    '    print(isequal);'

    lexed = lex(a)

    print(lexed)

    p = Parser(lexed)
    print()
    print([l for l in p.parse()])
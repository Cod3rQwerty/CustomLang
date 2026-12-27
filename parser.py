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
        return self.parse_comparatives()
        # BIDMAS

    def parse_comparatives(self):
        comps = ["IS_EQUAL", "IS_NOT_EQUAL",
                                    "GREATER_THAN_OR_EQUAL",
                                      "LESS_THAN_OR_EQUAL",
                                    "LESS_THAN", "GREATER_THAN"]
        expr = self.parse_modulo()
        while ((curr := self.get_current()) is not None and
                curr.token_type in comps):
            op = self.expect(*comps)
            right = self.parse_add_subtract()
            expr = nodes.BinOpNode(expr, op.token_type, right)
        return expr

    def parse_modulo(self):
        expr = self.parse_add_subtract()
        while (curr := self.get_current()) is not None and curr.token_type == "MOD":
            op = self.expect("MOD")
            right = self.parse_add_subtract()
            expr = nodes.BinOpNode(expr, op.token_type, right)
        return expr

    def parse_add_subtract(self):
        expr = self.parse_multiplty_divide()
        while (curr := self.get_current()) is not None and curr.token_type in ("PLUS", "SUBTRACT"):
            op = self.expect("PLUS", "SUBTRACT")
            right = self.parse_multiplty_divide()
            expr = nodes.BinOpNode(expr, op.token_type, right)
        return expr

    def parse_multiplty_divide(self):
        expr = self.parse_power()
        while (curr := self.get_current()) is not None and curr.token_type in ("MULTIPLY", "DIVIDE"):
            op = self.expect("MULTIPLY", "DIVIDE")
            right = self.parse_primary()
            expr = nodes.BinOpNode(expr, op.token_type, right)
        return expr

    def parse_power(self):
        expr = self.parse_primary()
        while (curr := self.get_current()) is not None and curr.token_type == "POWER":
            op = self.expect("POWER")
            right = self.parse_primary()
            expr = nodes.BinOpNode(expr, op.token_type, right)
        return expr
        
    def parse_primary(self):
        curr = self.get_current()
        if curr is None:
            raise SyntaxError("Unexpected EOF in parsing, did you miss a semicolon?")

        if curr.token_type == "BEGIN_PAREN":
            self.expect("BEGIN_PAREN")
            expr = self.parse_expr()
            self.expect("END_PAREN")
            return expr

        if curr.token_type == "FUNCTION":
            if curr.value == "input":
                self.expect("FUNCTION")
                self.expect("BEGIN_PAREN")
                try:
                    string = self.expect("STRING").value
                except SyntaxError:
                    string = ""
                self.expect("END_PAREN")
                return nodes.InputNode(string)

            return self.parse_function_call()

        if curr.token_type in ("NUMBER", "VARIABLE", "STRING"):
            tok = self.expect("NUMBER", "VARIABLE", "STRING")
            return self.parse_token(tok)

        raise SyntaxError(f"Unexpected token in expression: {curr}")

    def parse_function_call(self):
        func_name = self.expect("FUNCTION").value
        self.expect("BEGIN_PAREN")

        args = []

        while True:
            if (c := self.get_current()) is not None and c.token_type == "END_PAREN":
                break
            elif c is None:
                raise SyntaxError("Unexpected EOF")
            elif c.token_type == "COMMA":
                self.expect("COMMA")

            arg = self.parse_expr()
            args.append(nodes.ArgNode(arg))

        self.expect("END_PAREN")
        return nodes.FunctionCallNode(func_name, args)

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

        if curr.token_type == "FUNCTION":
            call_node = self.parse_function_call()
            self.expect("SEMICOLON")
            return call_node

        if curr.token_type == "DEF":
            self.expect("DEF")
            func_name = self.expect("FUNCTION").value
            self.expect("BEGIN_PAREN")

            params = []

            while True:
                if (c := self.get_current()) is not None and c.token_type == "END_PAREN":
                    break
                elif c is None:
                    raise SyntaxError("Unexpected EOF")
                elif c.token_type == "COMMA":
                    self.expect("COMMA")

                param_name = self.expect("VARIABLE").value
                params.append(nodes.ParamNode(param_name))

            self.expect("END_PAREN")
            self.expect("BEGIN_CPAREN")
            content = self.parse_till_token_type("END_CPAREN")
            self.expect("END_CPAREN")
            self.expect("SEMICOLON")

            return nodes.FunctionDefNode(func_name, params, content)

        if curr.token_type == "RETURN":
            self.expect("RETURN")
            return_content = nodes.ReturnNode(self.parse_expr())
            self.expect("SEMICOLON")
            return return_content

        
        if curr.token_type == "IF":
            self.expect("IF")
            self.expect("BEGIN_PAREN")
            cond = self.parse_expr()
            self.expect("END_PAREN")

            self.expect("BEGIN_CPAREN")
            body = self.parse_till_token_type("END_CPAREN")
            self.expect("END_CPAREN")

            cond_body_pairs: list[tuple[nodes.BaseNode, list[nodes.BaseNode]]] = [(cond, body)]
            else_body = None

            next = self.get_current()
            while next and next.token_type != "SEMICOLON":
                next = self.expect("SEMICOLON", "ELIF", "ELSE")

                if next.token_type == "ELIF":
                    self.expect("BEGIN_PAREN")
                    cond = self.parse_expr()
                    self.expect("END_PAREN")
                    self.expect("BEGIN_CPAREN")
                    body = self.parse_till_token_type("END_CPAREN")
                    self.expect("END_CPAREN")
                    cond_body_pairs.append((cond, body))

                if next.token_type == "ELSE":
                    self.expect("BEGIN_CPAREN")
                    else_body = self.parse_till_token_type("END_CPAREN")
                    self.expect("END_CPAREN")
                    try:
                        self.expect("SEMICOLON")
                    except SyntaxError:
                        pass
                    break

            return nodes.IfNode(cases=cond_body_pairs, else_body=else_body)

        if curr.token_type == "WHILE":
            self.expect("WHILE")

            self.expect("BEGIN_PAREN")
            cond = self.parse_expr()
            self.expect("END_PAREN")

            self.expect("BEGIN_CPAREN")
            body = self.parse_till_token_type("END_CPAREN")            
            self.expect("END_CPAREN")
            self.expect("SEMICOLON")

            return nodes.WhileLoopNode(cond, body)

        if curr.token_type == "FUNCTION" and curr.value == "print":
            self.expect("FUNCTION")
            self.expect("BEGIN_PAREN")
            content = self.parse_expr()
            self.expect("END_PAREN")
            self.expect("SEMICOLON")
            return nodes.PrintNode(content)

        raise NotImplementedError(f"Token type {curr.token_type} unimplemented at start of statement")

    def parse_till_token_type(self, *token_types):
        statements = []
        while (curr := self.get_current()) is not None and curr.token_type not in token_types:
            statements.append(self.parse_statement())
        return statements

    def parse(self) -> list[Any]:
        statements = []
        while self.get_current() is not None:
            statements.append(self.parse_statement())
        return statements

if __name__ == '__main__':
    a = 'def func(a, b) {' \
    '   print(a);' \
    '   print(b);' \
    '   return a + b;' \
    '};' \
    'func(1, 1 + 1);' \
    'print(func(2, 1));' \
    ''

    #a = 'num1 = 2 + (5*1); print(input())'

    lexed = lex(a)

    print(lexed)

    p = Parser(lexed)
    print()
    print([l for l in p.parse()])
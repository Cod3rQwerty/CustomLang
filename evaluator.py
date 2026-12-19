from typing import Any, Optional

import nodes
from parser import Parser
from lexer import lex

class Evaluator:
    def __init__(self, ast: list[nodes.BaseNode]) -> None:
        self.ast: list[nodes.BaseNode] = ast
        self.env: dict = {"__version__": "1.0.0", "True": True, "False": False}

    def eval_valnode(self, node: nodes.ValueNode):
        if not isinstance(node, nodes.VarNode):
            return node.value
        else:
            try:
                return self.env[node.name]
            except KeyError:
                raise SyntaxError(f"Variable {node.name} not assigned!")

    def eval_operation_node(self, node: nodes.BinOpNode):
        # ("PLUS", "SUBTRACT", "DIVIDE", "MULTIPLY", "IS_EQUAL", etc)
        match node.op:
            case "PLUS":
                return self.eval_node(node.left) + self.eval_node(node.right)
            case "SUBTRACT":
                return self.eval_node(node.left) - self.eval_node(node.right)
            case "DIVIDE":
                return self.eval_node(node.left) / self.eval_node(node.right)
            case "MULTIPLY":
                return self.eval_node(node.left) * self.eval_node(node.right)
            case "MOD":
                return self.eval_node(node.left) % self.eval_node(node.right)
            case "POWER":
                return self.eval_node(node.left) ** self.eval_node(node.right)
            case "IS_EQUAL":
                return self.eval_node(node.left) == self.eval_node(node.right)
            case "IS_NOT_EQUAL":
                return self.eval_node(node.left) != self.eval_node(node.right)
            case "LESS_THAN":
                return self.eval_node(node.left) < self.eval_node(node.right)
            case "GREATER_THAN":
                return self.eval_node(node.left) > self.eval_node(node.right)
            case "LESS_THAN_OR_EQUAL":
                return self.eval_node(node.left) <= self.eval_node(node.right)
            case "GREATER_THAN_OR_EQUAL":
                return self.eval_node(node.left) >= self.eval_node(node.right)
            case _:
                raise NotImplementedError(f"Unimplemented BinOpNode operation: {node.op}")
            

    def eval_node(self, node: nodes.BaseNode):
        if isinstance(node, nodes.ValueNode):
            return self.eval_valnode(node)

        if isinstance(node, nodes.BinOpNode):
            return self.eval_operation_node(node)

        if isinstance(node, nodes.InputNode):
            return input(node.value or "")

        raise RuntimeError(f"Unsupported node in eval_node: {type(node).__name__}")

    def is_truthy(self, object: Any):
        if object:
            return True
        # could add more here in future
        return False

    def evaluate(self, ast: Optional[list[nodes.BaseNode]] = None):
        for statement in self.ast if not ast else ast:
            if isinstance(statement, nodes.PrintNode):
                print(self.eval_node(statement.value))
            if isinstance(statement, nodes.InputNode):
                input(statement.value)

            if isinstance(statement, nodes.AssignNode):
                self.env[statement.name] = self.eval_node(statement.value)
            if isinstance(statement, nodes.IfNode):
                for case in statement.cases:
                    # case[0] = condition, case[1] = body
                    if self.is_truthy(self.eval_node(case[0])):
                        self.evaluate(case[1])
                        break
                else:
                    if statement.else_body:
                        self.evaluate(statement.else_body)
            if isinstance(statement, nodes.WhileLoopNode):
                while self.is_truthy(self.eval_node(statement.condition)):
                    self.evaluate(statement.body)
                


if __name__ == '__main__':
    a = 'num1 = input("Input hi or not: ");' \
    '    if (num1 == "hi") {' \
    '       print("hi");' \
    '    }' \
    '    else {' \
    '       print("not hi");' \
    '    };'

    a = 'num = 1;' \
    'should_add = 1 == 2;' \
    'while (num == 1) {' \
    '   print(num);' \
    '   print(should_add);' \
    '   if (should_add == (1 == 1)) {' \
    '       num = num + 1;' \
    '   }' \
    '   else {' \
    '   should_add = 1 == 1;' \
    '   }' \
    '}'

    a = '' \
    'var = input("inp:");' \
    'while (var != "hello") {' \
    '   var = input("inp:");' \
    '}' \
    '' \
    ''


    lexed = lex(a)
    #print(f"Lexed:\n{lexed}\n")
    p = Parser(lexed)
    parsed = p.parse()
    #print(f"Parsed:\n{parsed}\n")

    e = Evaluator(parsed)
    print("Evaluated")
    e.evaluate()
from typing import Any

import nodes
from parser import Parser
from lexer import lex

class Evaluator:
    def __init__(self, ast: list[nodes.BaseNode]) -> None:
        self.ast: list[nodes.BaseNode] = ast
        self.env: dict = {"__version__": "1.0.0"}

    def eval_valnode(self, node: nodes.ValueNode):
        if not isinstance(node, nodes.VarNode):
            return node.value
        else:
            try:
                return self.env[node.name]
            except KeyError:
                raise SyntaxError(f"Variable {node.name} not assigned!")

    def eval_operation_node(self, node: nodes.BinOpNode):
        # ("PLUS", "SUBTRACT", "DIVIDE", "MULTIPLY", "IS_EQUAL")
        match node.op:
            case "PLUS":
                return self.eval_node(node.left) + self.eval_node(node.right) # type: ignore
            case "SUBTRACT":
                return self.eval_node(node.left) - self.eval_node(node.right) # type: ignore
            case "DIVIDE":
                return self.eval_node(node.left) / self.eval_node(node.right) # type: ignore
            case "MULTIPLY":
                return self.eval_node(node.left) * self.eval_node(node.right) # type: ignore
            case "IS_EQUAL":
                return self.eval_node(node.left) == self.eval_node(node.right)
            

    def eval_node(self, node: nodes.BaseNode):
        if isinstance(node, nodes.ValueNode):
            return self.eval_valnode(node)

        if isinstance(node, nodes.BinOpNode):
            return self.eval_operation_node(node)

        if isinstance(node, nodes.InputNode):
            return input(node.value or "")

        raise RuntimeError(f"Unsupported node in eval_node: {type(node).__name__}")

    def evaluate(self):
        for statement in self.ast:
            if isinstance(statement, nodes.PrintNode):
                print(self.eval_node(statement.value))
            if isinstance(statement, nodes.InputNode):
                input(statement.value)
            if isinstance(statement, nodes.AssignNode):
                self.env[statement.name] = self.eval_node(statement.value)
                


if __name__ == '__main__':
    a = 'num1 = 1 * 2.0;' \
    '    num2 = "hi";' \
    '    isequal = num1 == num2;' \
    '    print(isequal);'

    a = 'num1 = input("What\'s your name? "); print("Hello, " + num1 + "!")'

    lexed = lex(a)
    #print(f"Lexed:\n{lexed}\n")
    p = Parser(lexed)
    parsed = p.parse()
    #print(f"Parsed:\n{parsed}\n")

    e = Evaluator(parsed)
    print("Evaluated")
    e.evaluate()
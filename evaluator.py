from typing import Any, Optional

import nodes

class Evaluator:
    def __init__(self, ast: list[nodes.BaseNode]) -> None:
        self.ast: list[nodes.BaseNode] = ast
        self.env: dict = {"__version__": "1.0.0", "True": True, "False": False}
        self.functions: dict[str, nodes.FunctionDefNode] = {}

    def eval_valnode(self, node: nodes.ValueNode):
        if not isinstance(node, nodes.VarNode):
            return node.value
        else:
            try:
                return self.env[node.name]
            except KeyError:
                raise SyntaxError(f"Variable {node.name} not assigned!")

    def eval_func_node(self, node: nodes.FunctionCallNode):
        name = node.name
        func_def = self.functions[name]
        args = node.args

        for i, arg in enumerate(args):
            self.env[arg.name if arg.name else func_def.params[i].name] = self.eval_node(arg.value) #type: ignore

        return self.evaluate(func_def.content)

    def eval_operation_node(self, node: nodes.BinOpNode):
        # ("PLUS", "SUBTRACT", "DIVIDE", "MULTIPLY", "IS_EQUAL", etc)
        match node.op:
            case "PLUS":
                return self.eval_node(node.left) + self.eval_node(node.right) #type: ignore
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

        if isinstance(node, nodes.FunctionCallNode):
            return self.eval_func_node(node)

        if isinstance(node, nodes.InputNode):
            return input(node.value or "")

        raise RuntimeError(f"Unsupported node in eval_node: {type(node).__name__}")

    def is_truthy(self, object: Any):
        if object:
            return True
        # could add more here in future
        return False

    def evaluate(self, ast: Optional[list[nodes.BaseNode]] = None, return_return_if_return: bool = True):
        for statement in self.ast if not ast else ast:
            if isinstance(statement, nodes.InputNode):
                input(statement.value)

            if isinstance(statement, nodes.FunctionCallNode) and statement.name == "print":
                print(self.eval_node(statement.args[0].value))

            elif isinstance(statement, nodes.FunctionCallNode):
                self.eval_func_node(statement)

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

            if isinstance(statement, nodes.FunctionDefNode):
                self.functions[statement.name] = statement

            if isinstance(statement, nodes.ReturnNode) and return_return_if_return:
                return self.eval_node(statement.value)


if __name__ == '__main__':
    from parser import Parser
    from lexer import lex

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

    a = 'def func(a, b) {' \
        '   print(a);' \
        '   print(b);' \
        '   if (b != 0) {return func(a, b - 1);} else {return a + b;}' \
        '};' \
        'print(func(1, 3 + 2));' \
        ''


    lexed = lex(a)
    #print(f"Lexed:\n{lexed}\n")
    p = Parser(lexed)
    parsed = p.parse()
    #print(f"Parsed:\n{parsed}\n")

    e = Evaluator(parsed)
    print("Evaluated")
    e.evaluate()
    #print(e.env)
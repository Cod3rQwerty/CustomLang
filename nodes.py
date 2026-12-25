from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional

class BaseNode:
    # Base class for all AST nodes
    pass

class ValueNode(BaseNode):
    # Base class for nodes which dont contain child nodes
    value: Any

############################ VALUE NODES ###################################

@dataclass
class NumberNode(ValueNode):
    value: float

@dataclass
class StrNode(ValueNode):
    value: str

@dataclass
class VarNode(ValueNode):

    name: str

############################## BASE NODES ###############################

@dataclass
class BinOpNode(BaseNode):
    left: Any
    op: str
    right: Any

@dataclass
class AssignNode(BaseNode):
    """used for assigning variables, not functions!"""
    name: str
    value: Any

@dataclass
class PrintNode(BaseNode):
    value: Any

@dataclass
class InputNode(BaseNode):
    value: str
    """Prompt"""

@dataclass
class IfNode(BaseNode):
    cases: list[tuple[BaseNode, list[BaseNode]]]
    """list of (condition, body) tupples"""
    else_body: Optional[list[BaseNode]] = None
    """nodess for else branch"""

@dataclass
class WhileLoopNode(BaseNode):
    condition: BaseNode
    body: list[BaseNode]

##### FUNCTIONS ##########

@dataclass
class ArgNode(BaseNode):
    value: BaseNode
    name: Optional[str] = None
    
@dataclass
class FunctionCallNode(BaseNode):
    name: str 
    args: list[ArgNode]

@dataclass
class ParamNode(BaseNode):
    name: str
    default: Optional[BaseNode] = None

@dataclass
class FunctionDefNode(BaseNode):
    name: str
    params: list[str]
    content: list[BaseNode]

@dataclass
class ReturnNode(BaseNode):
    value: BaseNode
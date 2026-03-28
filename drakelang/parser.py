from __future__ import annotations

from ast import literal_eval
from dataclasses import dataclass
from importlib.resources import files
from typing import Any

import tatsu


@dataclass
class Program:
    statements: list[Any]


@dataclass
class FunctionDef:
    name: str
    params: list[str]
    body: list[Any]


@dataclass
class IfStmt:
    condition: Any
    then_body: list[Any]
    else_body: list[Any]


@dataclass
class WhileStmt:
    condition: Any
    body: list[Any]


@dataclass
class AssignStmt:
    name: str
    value: Any


@dataclass
class PrintStmt:
    value: Any


@dataclass
class ReturnStmt:
    value: Any


@dataclass
class CallStmt:
    call: Any


@dataclass
class BinaryOp:
    left: Any
    op: str
    right: Any


@dataclass
class UnaryOp:
    op: str
    value: Any


@dataclass
class CallExpr:
    name: str
    args: list[Any]


@dataclass
class Identifier:
    name: str


@dataclass
class Number:
    value: int | float


@dataclass
class String:
    value: str


class DrakeSemantics:
    @staticmethod
    def _name_of(value):
        if isinstance(value, Identifier):
            return value.name
        return str(value)

    @staticmethod
    def _op_of(value):
        if isinstance(value, (list, tuple)):
            if not value:
                return ""
            return DrakeSemantics._op_of(value[-1])
        return str(value)

    @classmethod
    def _fold_binary(cls, ast):
        node = ast.left
        for item in ast.rest or []:
            if hasattr(item, "op"):
                op = cls._op_of(item.op)
                right = item.right
            else:
                op = cls._op_of(item[0])
                right = item[1]
            node = BinaryOp(left=node, op=op, right=right)
        return node

    def start(self, ast):
        return Program(statements=ast.body or [])

    def statements(self, ast):
        return list(ast)

    def function_def(self, ast):
        return FunctionDef(
            name=self._name_of(ast.name),
            params=ast.params or [],
            body=ast.body or [],
        )

    def param_list(self, ast):
        return [self._name_of(item) for item in ast.items_]

    def if_stmt(self, ast):
        else_body = getattr(ast, "else_branch", None) or []
        return IfStmt(
            condition=ast.condition,
            then_body=ast.then_body or [],
            else_body=else_body,
        )

    def while_stmt(self, ast):
        return WhileStmt(condition=ast.condition, body=ast.body or [])

    def assign_stmt(self, ast):
        return AssignStmt(name=self._name_of(ast.name), value=ast.value)

    def print_stmt(self, ast):
        return PrintStmt(value=ast.value)

    def return_stmt(self, ast):
        return ReturnStmt(value=ast.value)

    def call_stmt(self, ast):
        return CallStmt(call=ast.call)

    def comparison(self, ast):
        return self._fold_binary(ast)

    def addition(self, ast):
        return self._fold_binary(ast)

    def multiplication(self, ast):
        return self._fold_binary(ast)

    def unary(self, ast):
        if isinstance(ast, dict) or hasattr(ast, "op"):
            if getattr(ast, "op", None) is not None:
                return UnaryOp(op=self._op_of(ast.op), value=ast.value)
        return ast

    def call_expr(self, ast):
        return CallExpr(name=self._name_of(ast.name), args=ast.args or [])

    def arg_list(self, ast):
        return list(ast.items_)

    def identifier(self, ast):
        return Identifier(name=str(ast))

    def number(self, ast):
        value = str(ast)
        if "." in value:
            return Number(value=float(value))
        return Number(value=int(value))

    def string(self, ast):
        return String(value=literal_eval(str(ast)))


GRAMMAR = files("drakelang").joinpath("grammar.ebnf").read_text()


def parse_program(source: str) -> Program:
    return tatsu.parse(GRAMMAR, source, semantics=DrakeSemantics())

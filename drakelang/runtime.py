from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from drakelang.parser import (
    AssignStmt,
    BinaryOp,
    CallExpr,
    CallStmt,
    FunctionDef,
    Identifier,
    IfStmt,
    Number,
    PrintStmt,
    Program,
    ReturnStmt,
    String,
    UnaryOp,
    WhileStmt,
)


class DrakeRuntimeError(Exception):
    pass


class ReturnSignal(Exception):
    def __init__(self, value: Any):
        self.value = value


class Environment:
    def __init__(self, parent: Environment | None = None):
        self.parent = parent
        self.values: dict[str, Any] = {}

    def set(self, name: str, value: Any) -> None:
        scope = self._find_scope(name)
        if scope is None:
            self.values[name] = value
            return
        scope.values[name] = value

    def define(self, name: str, value: Any) -> None:
        self.values[name] = value

    def get(self, name: str) -> Any:
        if name in self.values:
            return self.values[name]
        if self.parent is not None:
            return self.parent.get(name)
        raise DrakeRuntimeError(f"Unknown identifier: {name}")

    def _find_scope(self, name: str) -> Environment | None:
        if name in self.values:
            return self
        if self.parent is not None:
            return self.parent._find_scope(name)
        return None


@dataclass
class UserFunction:
    name: str
    params: list[str]
    body: list[Any]
    closure: Environment

    def call(self, interpreter: "Interpreter", args: list[Any]) -> Any:
        if len(args) != len(self.params):
            raise DrakeRuntimeError(
                f"{self.name} expected {len(self.params)} args but got {len(args)}"
            )
        local_env = Environment(self.closure)
        for param, value in zip(self.params, args):
            local_env.define(param, value)
        try:
            interpreter.exec_block(self.body, local_env)
        except ReturnSignal as signal:
            return signal.value
        return None


class Interpreter:
    def __init__(self):
        self.globals = Environment()

    def run(self, program: Program) -> None:
        self.exec_block(program.statements, self.globals)

    def exec_block(self, statements: list[Any], env: Environment) -> None:
        previous = getattr(self, "env", None)
        self.env = env
        try:
            for stmt in statements:
                self.exec_stmt(stmt)
        finally:
            self.env = previous

    def exec_stmt(self, stmt: Any) -> None:
        if isinstance(stmt, FunctionDef):
            function = UserFunction(
                name=stmt.name,
                params=stmt.params,
                body=stmt.body,
                closure=self.env,
            )
            self.env.define(stmt.name, function)
            return

        if isinstance(stmt, AssignStmt):
            value = self.eval_expr(stmt.value)
            self.env.set(stmt.name, value)
            return

        if isinstance(stmt, PrintStmt):
            print(self.eval_expr(stmt.value))
            return

        if isinstance(stmt, ReturnStmt):
            raise ReturnSignal(self.eval_expr(stmt.value))

        if isinstance(stmt, CallStmt):
            self.eval_expr(stmt.call)
            return

        if isinstance(stmt, IfStmt):
            if self._is_truthy(self.eval_expr(stmt.condition)):
                self.exec_block(stmt.then_body, Environment(self.env))
            elif stmt.else_body:
                self.exec_block(stmt.else_body, Environment(self.env))
            return

        if isinstance(stmt, WhileStmt):
            while self._is_truthy(self.eval_expr(stmt.condition)):
                self.exec_block(stmt.body, Environment(self.env))
            return

        raise DrakeRuntimeError(f"Unsupported statement: {stmt!r}")

    def eval_expr(self, expr: Any) -> Any:
        if isinstance(expr, Number):
            return expr.value
        if isinstance(expr, String):
            return expr.value
        if isinstance(expr, Identifier):
            return self.env.get(expr.name)
        if isinstance(expr, UnaryOp):
            value = self.eval_expr(expr.value)
            if expr.op == "-":
                return -value
            if expr.op == "+":
                return +value
            raise DrakeRuntimeError(f"Unsupported unary operator: {expr.op}")
        if isinstance(expr, BinaryOp):
            left = self.eval_expr(expr.left)
            right = self.eval_expr(expr.right)
            return self.apply_binary(expr.op, left, right)
        if isinstance(expr, CallExpr):
            function = self.env.get(expr.name)
            if not isinstance(function, UserFunction):
                raise DrakeRuntimeError(f"{expr.name} is not callable")
            args = [self.eval_expr(arg) for arg in expr.args]
            return function.call(self, args)
        raise DrakeRuntimeError(f"Unsupported expression: {expr!r}")

    def apply_binary(self, op: str, left: Any, right: Any) -> Any:
        if op == "+":
            return left + right
        if op == "-":
            return left - right
        if op == "*":
            return left * right
        if op == "/":
            return left / right
        if op == "==":
            return left == right
        if op == "!=":
            return left != right
        if op == ">":
            return left > right
        if op == "<":
            return left < right
        if op == ">=":
            return left >= right
        if op == "<=":
            return left <= right
        raise DrakeRuntimeError(f"Unsupported operator: {op}")

    @staticmethod
    def _is_truthy(value: Any) -> bool:
        return bool(value)

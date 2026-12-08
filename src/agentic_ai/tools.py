"""A small, validated tool registry for agents."""
from __future__ import annotations

import ast
import json
import operator
from datetime import datetime, timezone
from typing import Any, Callable


class Tool:
    def __init__(self, name: str, description: str, parameters: dict[str, Any], function: Callable[..., Any]):
        self.name = name
        self.description = description
        self.parameters = parameters
        self.function = function

    def schema(self) -> dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters,
            },
        }


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        if tool.name in self._tools:
            raise ValueError(f"Tool already registered: {tool.name}")
        self._tools[tool.name] = tool

    def schemas(self) -> list[dict[str, Any]]:
        return [tool.schema() for tool in self._tools.values()]

    def execute(self, name: str, raw_arguments: str | dict[str, Any]) -> str:
        if name not in self._tools:
            return json.dumps({"error": f"Unknown tool: {name}"})
        try:
            args = json.loads(raw_arguments) if isinstance(raw_arguments, str) else raw_arguments
            if not isinstance(args, dict):
                raise ValueError("Tool arguments must be a JSON object.")
            result = self._tools[name].function(**args)
            return json.dumps({"result": result}, default=str)
        except Exception as exc:  # Return tool errors to the model for recovery.
            return json.dumps({"error": str(exc)})


_ALLOWED_BINARY = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.Div: operator.truediv, ast.Pow: operator.pow, ast.Mod: operator.mod,
}
_ALLOWED_UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def _safe_math(node: ast.AST) -> float:
    if isinstance(node, ast.Expression):
        return _safe_math(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_BINARY:
        return _ALLOWED_BINARY[type(node.op)](_safe_math(node.left), _safe_math(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_UNARY:
        return _ALLOWED_UNARY[type(node.op)](_safe_math(node.operand))
    raise ValueError("Only basic arithmetic expressions are allowed.")


def calculator(expression: str) -> float:
    """Evaluate basic arithmetic without eval() or arbitrary code execution."""
    if len(expression) > 100:
        raise ValueError("Expression is too long.")
    return _safe_math(ast.parse(expression, mode="eval"))


def utc_time() -> str:
    return datetime.now(timezone.utc).isoformat()


def default_registry() -> ToolRegistry:
    registry = ToolRegistry()
    registry.register(Tool(
        "calculator", "Evaluate a basic arithmetic expression.",
        {"type": "object", "properties": {"expression": {"type": "string"}},
         "required": ["expression"], "additionalProperties": False},
        calculator,
    ))
    registry.register(Tool(
        "utc_time", "Get the current UTC date and time.",
        {"type": "object", "properties": {}, "additionalProperties": False},
        utc_time,
    ))
    return registry

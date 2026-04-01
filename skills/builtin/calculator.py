"""Built-in skill: safe math expression evaluator."""

import ast
import operator
from src.skills.engine import BaseSkill

SAFE_OPS = {
    ast.Add: operator.add, ast.Sub: operator.sub,
    ast.Mult: operator.mul, ast.Div: operator.truediv,
    ast.Pow: operator.pow, ast.USub: operator.neg,
    ast.Mod: operator.mod,
}


def safe_eval(expr: str):
    def _eval(node):
        if isinstance(node, ast.Constant):
            return node.value
        elif isinstance(node, ast.BinOp):
            return SAFE_OPS[type(node.op)](_eval(node.left), _eval(node.right))
        elif isinstance(node, ast.UnaryOp):
            return SAFE_OPS[type(node.op)](_eval(node.operand))
        raise ValueError("Unsafe expression")
    return _eval(ast.parse(expr, mode="eval").body)


class CalculatorSkill(BaseSkill):
    name = "calculator"
    description = "Evaluates math expressions"
    triggers = ["calculate", "compute", "what is", "how much is", "solve"]

    def run(self, input: str) -> str:
        # Extract the math part
        expr = input
        for trigger in self.triggers:
            expr = expr.lower().replace(trigger, "").strip()
        expr = expr.strip("?").strip()

        try:
            result = safe_eval(expr)
            return f"Result: {expr} = {result}"
        except Exception:
            return ""  # Fall through to LLM if not a math expression

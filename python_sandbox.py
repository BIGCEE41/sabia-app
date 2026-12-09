import ast
import re

class PythonSandboxError(Exception):
    pass


class ReturnFromFunction(Exception):
    def __init__(self, value): self.value = value


class UserFunction:
    def __init__(self, args, body): self.args, self.body = args, body


def run_python(source):
    """Interpret a small beginner-Python subset without exec/eval or imports."""
    if len(source) > 5000:
        return "Please keep each example under 5,000 characters."
    try:
        tree = ast.parse(source, mode="exec")
    except SyntaxError as exc:
        return f"SyntaxError on line {exc.lineno}: {exc.msg}"
    if sum(1 for _ in ast.walk(tree)) > 1000:
        return "This example is too large. Try a shorter program."

    state = {"steps": 0, "depth": 0, "output": []}
    builtins = {"len": len, "int": int, "float": float, "str": str, "bool": bool,
                "range": range, "abs": abs, "min": min, "max": max, "sum": sum}

    def step():
        state["steps"] += 1
        if state["steps"] > 5000:
            raise PythonSandboxError("Program stopped: it used too many steps.")

    def safe_value(value):
        if isinstance(value, (str, list, tuple)) and len(value) > 10000:
            raise PythonSandboxError("Result is too large. Try a smaller value.")
        if isinstance(value, int) and value.bit_length() > 4096:
            raise PythonSandboxError("Number is too large. Try a smaller value.")
        return value

    def display(value, depth=0):
        if depth > 3: return "..."
        if isinstance(value, (list, tuple)):
            items = [display(item, depth + 1) for item in value[:40]]
            if len(value) > 40: items.append("...")
            opening, closing = ("[", "]") if isinstance(value, list) else ("(", ")")
            return (opening + ", ".join(items) + closing)[:1000]
        if isinstance(value, str): return repr(value[:300])
        if isinstance(value, UserFunction): return "<function>"
        return str(value)[:300]

    def eval_expr(node, env):
        step()
        if isinstance(node, ast.Constant): return node.value
        if isinstance(node, ast.Name):
            if node.id in env: return env[node.id]
            if node.id in builtins: return builtins[node.id]
            raise PythonSandboxError(f"Name '{node.id}' is not defined.")
        if isinstance(node, ast.List): return [eval_expr(x, env) for x in node.elts]
        if isinstance(node, ast.Tuple): return tuple(eval_expr(x, env) for x in node.elts)
        if isinstance(node, ast.BinOp):
            left, right = eval_expr(node.left, env), eval_expr(node.right, env)
            if isinstance(node.op, ast.Add) and isinstance(left, (str, list, tuple)) and isinstance(right, type(left)) and len(left) + len(right) > 10000:
                raise PythonSandboxError("Combined text or list is too large. Keep it under 10,000 items.")
            if isinstance(node.op, ast.Mult):
                sequence, count = (left, right) if isinstance(right, int) else (right, left)
                if isinstance(sequence, (str, list, tuple)) and isinstance(count, int) and len(sequence) * max(0, count) > 10000:
                    raise PythonSandboxError("Repeated text or list is too large. Keep it under 10,000 items.")
            ops = {ast.Add: lambda a,b: a+b, ast.Sub: lambda a,b: a-b,
                   ast.Mult: lambda a,b: a*b, ast.Div: lambda a,b: a/b,
                   ast.FloorDiv: lambda a,b: a//b, ast.Mod: lambda a,b: a%b}
            op = ops.get(type(node.op))
            if not op: raise PythonSandboxError("That operator is not supported in this beginner runner.")
            return safe_value(op(left, right))
        if isinstance(node, ast.UnaryOp):
            value = eval_expr(node.operand, env)
            if isinstance(node.op, ast.USub): return -value
            if isinstance(node.op, ast.UAdd): return +value
            if isinstance(node.op, ast.Not): return not value
            raise PythonSandboxError("That unary operator is not supported yet.")
        if isinstance(node, ast.BoolOp):
            values = [eval_expr(x, env) for x in node.values]
            return all(values) if isinstance(node.op, ast.And) else any(values)
        if isinstance(node, ast.Compare):
            left = eval_expr(node.left, env)
            checks = {ast.Eq: lambda a,b:a==b, ast.NotEq: lambda a,b:a!=b,
                      ast.Lt: lambda a,b:a<b, ast.LtE: lambda a,b:a<=b,
                      ast.Gt: lambda a,b:a>b, ast.GtE: lambda a,b:a>=b,
                      ast.In: lambda a,b:a in b, ast.NotIn: lambda a,b:a not in b}
            for op_node, comparator in zip(node.ops, node.comparators):
                right = eval_expr(comparator, env)
                check = checks.get(type(op_node))
                if not check: raise PythonSandboxError("That comparison is not supported yet.")
                if not check(left, right): return False
                left = right
            return True
        if isinstance(node, ast.IfExp):
            return eval_expr(node.body if eval_expr(node.test, env) else node.orelse, env)
        if isinstance(node, ast.Subscript):
            value, index = eval_expr(node.value, env), eval_expr(node.slice, env)
            if not isinstance(value, (list, tuple, str)): raise PythonSandboxError("Only lists, tuples, and text can be indexed.")
            return value[index]
        if isinstance(node, ast.Slice):
            return slice(eval_expr(node.lower, env) if node.lower else None,
                         eval_expr(node.upper, env) if node.upper else None,
                         eval_expr(node.step, env) if node.step else None)
        if isinstance(node, ast.JoinedStr):
            pieces = []
            for item in node.values:
                if isinstance(item, ast.Constant): pieces.append(str(item.value))
                elif isinstance(item, ast.FormattedValue):
                    value = eval_expr(item.value, env)
                    if item.conversion == 114: value = repr(value)
                    elif item.conversion == 97: value = ascii(value)
                    else: value = display(value)
                    if item.format_spec:
                        spec = eval_expr(item.format_spec, env)
                        if len(spec) > 10 or not re.fullmatch(r"(?:\.\d{1,4})?[feds]?", spec):
                            raise PythonSandboxError("Use a simple format such as :.2f.")
                        value = format(value, spec)
                    pieces.append(value)
            return "".join(pieces)
        if isinstance(node, ast.Call):
            args = [eval_expr(x, env) for x in node.args]
            if isinstance(node.func, ast.Name) and node.func.id == "print":
                if len(state["output"]) < 100:
                    state["output"].append(" ".join(display(x) for x in args)[:1000])
                return None
            if isinstance(node.func, ast.Attribute):
                target = eval_expr(node.func.value, env)
                if node.func.attr == "append" and isinstance(target, list) and len(args) == 1:
                    if len(target) >= 10000: raise PythonSandboxError("This list is too large.")
                    target.append(args[0]); return None
                raise PythonSandboxError("Only list.append() is available as a method.")
            if not isinstance(node.func, ast.Name): raise PythonSandboxError("Only simple function calls are supported.")
            name = node.func.id
            if name in builtins:
                if node.keywords: raise PythonSandboxError("Keyword arguments are not supported for built-in functions yet.")
                if name == "range":
                    result = range(*args)
                    if len(result) > 1000: raise PythonSandboxError("Keep loops under 1,000 repetitions.")
                    return result
                return safe_value(builtins[name](*args))
            function = env.get(name)
            if not isinstance(function, UserFunction): raise PythonSandboxError(f"Function '{name}' is not available.")
            if len(args) != len(function.args): raise PythonSandboxError(f"'{name}' expects {len(function.args)} argument(s).")
            if state["depth"] >= 20: raise PythonSandboxError("Function call depth limit reached.")
            local_env = dict(env)
            local_env.update(zip(function.args, args))
            state["depth"] += 1
            try:
                for statement in function.body: run_stmt(statement, local_env)
            except ReturnFromFunction as returned:
                return returned.value
            finally:
                state["depth"] -= 1
            return None
        raise PythonSandboxError(f"{type(node).__name__} is not supported in this beginner runner.")

    def run_stmt(node, env):
        step()
        if isinstance(node, ast.Assign):
            if len(node.targets) != 1 or not isinstance(node.targets[0], ast.Name):
                raise PythonSandboxError("Assign values to one variable at a time.")
            env[node.targets[0].id] = safe_value(eval_expr(node.value, env)); return
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            env[node.target.id] = safe_value(eval_expr(node.value, env)); return
        if isinstance(node, ast.AugAssign) and isinstance(node.target, ast.Name):
            old = env.get(node.target.id)
            right = eval_expr(node.value, env)
            ops = {ast.Add: lambda a,b:a+b, ast.Sub: lambda a,b:a-b, ast.Mult: lambda a,b:a*b}
            op = ops.get(type(node.op))
            if old is None or not op: raise PythonSandboxError("That update operation is not supported.")
            env[node.target.id] = safe_value(op(old, right)); return
        if isinstance(node, ast.Expr): eval_expr(node.value, env); return
        if isinstance(node, ast.If):
            branch = node.body if eval_expr(node.test, env) else node.orelse
            for statement in branch: run_stmt(statement, env)
            return
        if isinstance(node, ast.For) and isinstance(node.target, ast.Name):
            values = eval_expr(node.iter, env)
            if not isinstance(values, (list, tuple, str, range)):
                raise PythonSandboxError("for loops can iterate over a list, tuple, text, or range().")
            if len(values) > 1000: raise PythonSandboxError("Keep loops under 1,000 repetitions.")
            for value in values:
                env[node.target.id] = value
                for statement in node.body: run_stmt(statement, env)
            for statement in node.orelse: run_stmt(statement, env)
            return
        if isinstance(node, ast.FunctionDef):
            if node.decorator_list or node.args.defaults or node.args.vararg or node.args.kwarg or node.args.kwonlyargs:
                raise PythonSandboxError("Use a simple function with named parameters and no decorators.")
            env[node.name] = UserFunction([arg.arg for arg in node.args.args], node.body); return
        if isinstance(node, ast.Return): raise ReturnFromFunction(eval_expr(node.value, env) if node.value else None)
        if isinstance(node, ast.Pass): return
        raise PythonSandboxError(f"{type(node).__name__} is not supported in this beginner runner.")

    try:
        env = {}
        for statement in tree.body: run_stmt(statement, env)
        return "\n".join(state["output"]) if state["output"] else "Program ran successfully (no printed output)."
    except Exception as exc:
        if isinstance(exc, (KeyboardInterrupt, SystemExit)): raise
        message = str(exc) or type(exc).__name__
        return f"{type(exc).__name__}: {message}"



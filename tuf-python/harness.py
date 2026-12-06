"""Runs a solution against the testcases.txt next to it.

Each solution*.py ends with a few lines that find this file and call
run(Solution().<method>). tuf writes it next to the problem directories and
keeps it up to date; edit it in tuf, not here.
"""

import inspect
import json
import re
import sys
import traceback
from pathlib import Path


class TreeNode:
    """The judge's usual binary tree node. Solutions don't define it: the
    judge supplies it. When the starter's commented-out definition differs
    (some problems use .val instead of .data), run() uses that one instead."""

    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right


def commented_tree_node(source):
    """Returns the class from the starter's commented-out TreeNode definition,
    "# class TreeNode(object):" and the indented comment lines after it, or
    None when there isn't a usable one."""
    lines = source.splitlines()
    for i, line in enumerate(lines):
        m = re.match(r"\s*#(\s*)class TreeNode\b", line)
        if not m:
            continue
        indent = m.group(1)
        body = [line.split("#", 1)[1][len(indent):]]
        for nxt in lines[i + 1:]:
            stripped = nxt.strip()
            if not stripped.startswith("#"):
                break
            text = stripped[1:]
            if text.strip() and not (text.startswith(indent) and text[len(indent):][:1].isspace()):
                break
            body.append(text[len(indent):])
        namespace = {}
        try:
            exec("\n".join(body), namespace)
            cls = namespace["TreeNode"]
            cls(0)
        except Exception:
            return None
        return cls
    return None


def build_tree(value, cls=TreeNode):
    """Builds a tree of cls from the judge's level order: "1 4 null 4 2",
    space separated, null for a missing child. A lone node can be a bare
    number, and a JSON list works too."""
    tokens = value if isinstance(value, list) else str(value).split()
    vals = [None if t in (None, "null", "None") else int(t) for t in tokens]
    if not vals or vals[0] is None:
        return None
    root = cls(vals[0])
    queue, i = [root], 1
    for node in queue:
        if i >= len(vals):
            break
        for side in ("left", "right"):
            if i < len(vals) and vals[i] is not None:
                child = cls(vals[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root


def read_cases(path):
    """Yields (input, output) from testcases.txt's blank-line-separated
    "input:" / "output:" blocks. output is "" when it isn't known."""
    for block in re.split(r"\n\s*\n", path.read_text().strip()):
        fields = {}
        for line in block.splitlines():
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
        yield fields["input"], fields.get("output", "")


def parse(value):
    try:
        return json.loads(value)
    except json.JSONDecodeError:
        return value


def canonical(value, any_order):
    """With any_order, lists compare as multisets at every level of nesting."""
    if any_order and isinstance(value, list):
        return sorted((canonical(v, any_order) for v in value), key=json.dumps)
    return value


def tree_node(method):
    """Returns the node class for a tree problem, or None for any other.
    A tree problem's starter mentions TreeNode (in its commented-out
    definition), so the solution's source does too. A TreeNode the solution
    defines itself wins, then the commented-out one, then the judge's usual."""
    try:
        source = Path(inspect.getsourcefile(method)).read_text()
    except (OSError, TypeError):
        return None
    if "TreeNode" not in source:
        return None
    return method.__func__.__globals__.get("TreeNode") or commented_tree_node(source) or TreeNode


def call(method, args, tree):
    """Calls method with a case's input, the judge's JSON object of named
    arguments. When its names are the method's (in any order) they go in by
    name; otherwise by position (tree problems call the input "s", the method
    "root"). In a tree problem, tree is the node class and parameters named
    root* get a tree of it."""
    inputs = json.loads(args)
    params = list(inspect.signature(method).parameters)
    if not tree and set(inputs) == set(params):
        return method(**inputs)
    values = list(inputs.values())
    if len(values) != len(params):
        raise TypeError(f"input has {len(values)} values, {method.__name__} takes {params}")
    return method(*(build_tree(v, tree) if tree and p.startswith("root") else v for p, v in zip(params, values)))


def run(method, any_order=False):
    """Checks method against every case in the testcases.txt next to the
    solution, prints PASS / FAIL per case and exits non-zero on a failure."""
    solution = Path(inspect.getsourcefile(method))
    tree = tree_node(method)
    if tree:
        method.__func__.__globals__.setdefault("TreeNode", tree)

    failed = 0
    for n, (args, want) in enumerate(read_cases(solution.with_name("testcases.txt")), 1):
        try:
            got = json.dumps(call(method, args, tree))
        except Exception:
            failed += 1
            print(f"case {n}: ERROR  input {args}")
            traceback.print_exc(file=sys.stdout)
            continue
        if not want:
            print(f"case {n}: ?      got {got} (no expected output)")
        elif canonical(parse(got), any_order) == canonical(parse(want), any_order):
            print(f"case {n}: PASS   {got}")
        else:
            failed += 1
            print(f"case {n}: FAIL   input {args}\n        got  {got}\n        want {want}")
    sys.exit(1 if failed else 0)

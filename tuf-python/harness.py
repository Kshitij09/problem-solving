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
    """The judge's binary tree node. Solutions never define it: the judge
    supplies it, and run() puts this one in the solution's globals."""

    def __init__(self, val=0, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right


def build_tree(value):
    """Builds a tree from the judge's level order: "1 4 null 4 2", space
    separated, null for a missing child. A lone node can be a bare number,
    and a JSON list works too."""
    tokens = value if isinstance(value, list) else str(value).split()
    vals = [None if t in (None, "null", "None") else int(t) for t in tokens]
    if not vals or vals[0] is None:
        return None
    root = TreeNode(vals[0])
    queue, i = [root], 1
    for node in queue:
        if i >= len(vals):
            break
        for side in ("left", "right"):
            if i < len(vals) and vals[i] is not None:
                child = TreeNode(vals[i])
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


def is_tree_problem(method):
    """A tree problem's starter mentions TreeNode (in its commented-out
    definition), so the solution's source does too."""
    try:
        return "TreeNode" in Path(inspect.getsourcefile(method)).read_text()
    except (OSError, TypeError):
        return False


def call(method, args, tree):
    """Calls method with a case's input, the judge's JSON object of named
    arguments. When its names are the method's (in any order) they go in by
    name; otherwise by position (tree problems call the input "s", the method
    "root"). In a tree problem, parameters named root* get a TreeNode."""
    inputs = json.loads(args)
    params = list(inspect.signature(method).parameters)
    if not tree and set(inputs) == set(params):
        return method(**inputs)
    values = list(inputs.values())
    if len(values) != len(params):
        raise TypeError(f"input has {len(values)} values, {method.__name__} takes {params}")
    return method(*(build_tree(v) if tree and p.startswith("root") else v for p, v in zip(params, values)))


def run(method, any_order=False):
    """Checks method against every case in the testcases.txt next to the
    solution, prints PASS / FAIL per case and exits non-zero on a failure."""
    solution = Path(inspect.getsourcefile(method))
    tree = is_tree_problem(method)
    if tree:
        method.__func__.__globals__.setdefault("TreeNode", TreeNode)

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

# 42. Preorder Traversal
# https://takeuforward.org/practice/dsa/preorder-traversal

# @code=begin
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.data= val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def preorder(self, root):
        visited = []
        stack = deque()
        cur = root
        while cur is not None:
            visited.append(cur.data)
            stack.append(cur)
            if cur.left is not None:
                cur = cur.left
            else:
                cur = None
                while cur is None and len(stack) > 0:
                    cur = stack.pop()
                    cur = cur.right
        return visited
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt. Not submitted.
    import json
    import re
    import sys
    import traceback
    from pathlib import Path

    # True when the problem accepts the answer in any order: lists are then
    # compared as multisets, at every level of nesting.
    ANY_ORDER = False

    def parse(value):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return value

    def canonical(value):
        if ANY_ORDER and isinstance(value, list):
            return sorted((canonical(v) for v in value), key=json.dumps)
        return value

    def read_cases(path):
        for block in re.split(r"\n\s*\n", path.read_text().strip()):
            fields = {}
            for line in block.splitlines():
                key, _, value = line.partition(":")
                fields[key.strip()] = value.strip()
            yield fields["input"], fields.get("output", "")
    import inspect

    # The judge's TreeNode. It isn't in the submitted code; the judge supplies it.
    class TreeNode:
        def __init__(self, val=0, left=None, right=None):
            self.data = val
            self.left = left
            self.right = right

    def build_tree(value):
        # The judge writes a tree in level order, space separated, with null for a
        # missing child: "1 4 null 4 2". A lone node can come as a bare number.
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

    def run(args):
        # Inputs go in by position: the judge's names ("s") needn't match the
        # method's ("root"). Parameters named root* get a TreeNode.
        method = Solution().preorder
        params = list(inspect.signature(method).parameters)
        values = list(json.loads(args).values())
        return method(*(build_tree(v) if p.startswith("root") else v for p, v in zip(params, values)))

    failed = 0
    for n, (args, want) in enumerate(read_cases(Path(__file__).with_name("testcases.txt")), 1):
        try:
            got = json.dumps(run(args))
        except Exception:
            failed += 1
            print(f"case {n}: ERROR  input {args}")
            traceback.print_exc(file=sys.stdout)
            continue
        if not want:
            print(f"case {n}: ?      got {got} (no expected output)")
        elif canonical(parse(got)) == canonical(parse(want)):
            print(f"case {n}: PASS   {got}")
        else:
            failed += 1
            print(f"case {n}: FAIL   input {args}\n        got  {got}\n        want {want}")
    sys.exit(1 if failed else 0)

# 204. Zig Zag or Spiral Traversal
# https://takeuforward.org/practice/dsa/zig-zag-or-spiral-traversal

# @code=begin
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def zigzagLevelOrder(self, root):
        ltr = True
        q = deque([root]) if root else []
        levels = []
        while len(q) > 0:
            size = len(q)
            level = []
            for _ in range(size):
                node = q.popleft()
                level.append(node.val)
                if node.left: q.append(node.left)
                if node.right: q.append(node.right)
            levels.append(level if ltr else list(reversed(level)))
            ltr = not ltr
        return levels
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().zigzagLevelOrder, any_order=False)

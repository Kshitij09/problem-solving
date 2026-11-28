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
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().preorder, any_order=False)

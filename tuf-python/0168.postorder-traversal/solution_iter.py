# 168. Postorder Traversal
# https://takeuforward.org/practice/dsa/postorder-traversal

# @code=begin
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.data = val
#         self.left = left
#         self.right = right
#
"""
5, 1, 2, 8, null, 4, 5, null, 6

postorder: 6 8 1 4 5 2 5
p: 6 8
st: 5 2 1 8
c: x
5
 1
  8
   x
   6
 2
  4
  5
"""
class Solution:
    def postorder(self, root):
        visited, stack, cur, last = [], [], root, None
        while cur or stack:
            while cur:
                stack.append(cur)
                cur = cur.left
            top = stack[-1]
            if top.right and top.right is not last:
                cur = top.right
                continue
            visited.append(top.data)
            last = stack.pop()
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
    run(Solution().postorder, any_order=False)

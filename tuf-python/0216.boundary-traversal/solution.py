# 216. Boundary Traversal
# https://takeuforward.org/practice/dsa/boundary-traversal

# @code=begin
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.data = val
#         self.left = left
#         self.right = right
"""
             1
         2      x
      4    9
    6  5  3  x
         7 8
"""
def is_leaf(node):
    return not node.left and not node.right

def left_edge(root):
    values, stack, cur = [], [], root
    while cur or stack:
        if not is_leaf(cur):
            values.append(cur.data)
        cur = cur.left or cur.right
    return values

def right_edge_bottom_up(root):
    values, stack, cur = [], [], root
    while cur or stack:
        if not is_leaf(cur):
            values.append(cur.data)
        cur = cur.right or cur.left
    return values[::-1]

def leaves_left_to_right(root):
    leaves, stack, cur = [], [], root
    while cur or stack:
        while cur:
            if is_leaf(cur):
                leaves.append(cur.data)
            stack.append(cur)
            cur = cur.left
        cur = stack.pop().right
    return leaves

class Solution:
    def boundary(self, root):
        values = []
        if not root: return values
        values.append(root.data)
        if is_leaf(root): return values
        values += left_edge(root.left)
        values += leaves_left_to_right(root)
        values += right_edge_bottom_up(root.right)
        return values
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().boundary, any_order=False)

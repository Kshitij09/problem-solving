# 239. Children Sum Property in Binary Tree
# https://takeuforward.org/practice/dsa/children-sum-property-in-binary-tree

# @code=begin
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def is_leaf(node):
    return node.left is None and node.right is None

def holds(node):
    if node is None or is_leaf(node): return True
    sum = node.left.val if node.left else 0
    sum += node.right.val if node.right else 0
    return sum == node.val and holds(node.left) and holds(node.right)

class Solution:
    def checkChildrenSum(self, root) -> bool:
        return holds(root)
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().checkChildrenSum, any_order=False)

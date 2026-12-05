# 32. Inorder Traversal
# https://takeuforward.org/practice/dsa/inorder-traversal

# @code=begin
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.data = val
#         self.left = left
#         self.right = right

def traverse(node, visited):
    if node.left is not None:
        traverse(node.left, visited)
    visited.append(node.data)
    if node.right is not None:
        traverse(node.right, visited)

class Solution:
    def inorder(self, root):
        visited = []
        traverse(root, visited)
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
    run(Solution().inorder, any_order=False)

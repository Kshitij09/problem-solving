# 4. Level Order Traversal
# https://takeuforward.org/practice/dsa/level-order-traversal

# @code=begin
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.data = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root):
        visited = []
        parents = [root] if root else []
        while parents:
            children = []
            for p in parents:
                if p.left: children.append(p.left)
                if p.right: children.append(p.right)

            visited.append([p.data for p in parents])

            parents = children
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
    run(Solution().levelOrder, any_order=False)

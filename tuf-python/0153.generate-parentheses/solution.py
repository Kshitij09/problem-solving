# 153. Generate Parentheses
# https://takeuforward.org/practice/dsa/generate-parentheses
from itertools import combinations


#
# 2
# ()() (())
# (
#  ((
#   (()
#    (())
#  ()
#
#
# @code=begin
def build(prefix, valid_strings, opened, closed, pairs):
    if len(prefix) == 2*pairs:
        valid_strings.append(''.join(prefix))
        return
    if opened < pairs:
        prefix.append('(')
        build(prefix, valid_strings, opened + 1, closed, pairs)
        del prefix[-1]
    if closed < opened:
        prefix.append(')')
        build(prefix, valid_strings, opened, closed + 1, pairs)
        del prefix[-1]

class Solution:
    def generateParenthesis(self, n):
        valid_strings = []
        build(prefix=[], valid_strings=valid_strings, opened=0, closed=0, pairs=n)
        return valid_strings
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().generateParenthesis, any_order=False)

# 138. Find the repeating and missing number
# https://takeuforward.org/practice/dsa/find-the-repeating-and-missing-number

# @code=begin
class Solution:
    def findMissingRepeatingNumbers(self, nums):
        n = len(nums)
        seen = [False] * (n+1)
        dup = None
        for num in nums:
            if seen[num]:
                dup = num
            seen[num] = True
        missing = next(i for i in range(1, n + 1) if not seen[i])
        return dup, missing
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().findMissingRepeatingNumbers, any_order=False)

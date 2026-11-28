# 12. Kadane's Algorithm
# https://takeuforward.org/practice/dsa/kadane's-algorithm

# @code=begin
class Solution:
    def maxSubArray(self, nums):
        sum = 0
        max_sum = float("-inf")
        for num in nums:
            sum += num
            max_sum = max(sum, max_sum)
            sum = max(0, sum)
        return max_sum
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().maxSubArray, any_order=False)

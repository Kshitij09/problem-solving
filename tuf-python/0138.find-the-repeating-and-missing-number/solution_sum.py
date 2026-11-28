# 138. Find the repeating and missing number
# https://takeuforward.org/practice/dsa/find-the-repeating-and-missing-number

# @code=begin
class Solution:
    def findMissingRepeatingNumbers(self, nums):
        n = len(nums)
        sum_n = sum(range(1, n+1))
        sum_nums = sum(nums)
        # assume x is missing and y is duplicate
        x_minus_y = sum_n - sum_nums

        sum_n_sqr = sum(i*i for i in range(1, n+1))
        sum_nums_sqr = sum(i*i for i in nums)
        xsqr_minus_ysqr = sum_n_sqr - sum_nums_sqr
        x_plus_y = xsqr_minus_ysqr // x_minus_y

        x = (x_plus_y + x_minus_y) // 2
        y = x_plus_y - x
        # expected order (duplicate, missing)
        return y, x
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

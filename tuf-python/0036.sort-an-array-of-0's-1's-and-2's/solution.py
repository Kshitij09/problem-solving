# 36. Sort an array of 0's 1's and 2's
# https://takeuforward.org/practice/dsa/sort-an-array-of-0's-1's-and-2's

# 0 0 0 0 1 1 1 0 2 1 2 2
#         i
#             j
#                   k
# upto i - all zeros
# i+1 to j - ones
# j+1 to k-1 - unsorted
# k to end - twos
# i - 4
# j - 6
# k - n
# @code=begin
class Solution:
    def sortZeroOneTwo(self, nums):
        n = len(nums)
        i = 0   # next zero, first one
        j = 0   # next one, j-1 is last one.
        k = n-1 # next two, currently unknown
        # j to k are unsorted
        while j <= k:
            match nums[j]:
                case 0:
                    nums[i], nums[j] =  nums[j], nums[i]
                    i += 1
                    j += 1
                case 1:
                    j += 1
                case 2:
                    nums[k], nums[j] = nums[j], nums[k]
                    k -= 1
                case _:
                    raise ValueError(f"expected 0,1 or 2, got {nums[j]}")
        return nums
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().sortZeroOneTwo, any_order=False)

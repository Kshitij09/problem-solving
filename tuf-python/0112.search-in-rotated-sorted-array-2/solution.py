# 112. Search in rotated sorted array-II
# https://takeuforward.org/practice/dsa/search-in-rotated-sorted-array-2

#
# 4 4 4 4 5 5 2 3 4
#         x
# @code=begin
class Solution:
    def searchInARotatedSortedArrayII(self, nums, k):
        low, high = 0, len(nums) - 1
        while low <= high:
            mid = low + (high-low) // 2
            if nums[mid] == k:
                return True
            if nums[mid] == nums[low] and nums[mid] == nums[high]:
                low += 1
                high -= 1
            elif nums[mid] < nums[high]:
                if nums[mid] < k <= nums[high]:
                    low = mid + 1
                else:
                    high = mid - 1
            else:
                if nums[low] <= k < nums[mid]:
                    high = mid - 1
                else:
                    low = mid + 1
        return False
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().searchInARotatedSortedArrayII, any_order=False)

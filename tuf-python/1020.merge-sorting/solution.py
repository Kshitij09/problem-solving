# 1020. Merge Sorting
# https://takeuforward.org/practice/dsa/merge-sorting

# @code=begin
class Solution:
    def merge(self, nums, start, mid, end):
        merged = []
        i, j = start, mid
        while i < mid and j < end:
            if nums[i] <= nums[j]:
                merged.append(nums[i])
                i += 1
            else:
                merged.append(nums[j])
                j += 1
        merged.extend(nums[i:mid])
        merged.extend(nums[j:end])
        nums[start:end] = merged

    def merge_sort(self, nums, start, end):
        if end - start <= 1:
            return
        mid = start + (end - start) // 2
        self.merge_sort(nums, start, mid)
        self.merge_sort(nums, mid, end)
        self.merge(nums, start, mid, end)
    def mergeSort(self, nums):
        self.merge_sort(nums, 0, len(nums))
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
    run(Solution().mergeSort, any_order=False)

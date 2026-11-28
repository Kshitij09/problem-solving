# 152. Reverse Pairs
# https://takeuforward.org/practice/dsa/reverse-pairs

# @code=begin
def count_cross_pairs(nums, start, mid, end):
    i, j = start, mid
    reverse = 0
    while i < mid and j < end:
        if nums[i] <= 2*nums[j]:
            i += 1
        else:
            reverse += (mid - i)
            j += 1
    return reverse


def merge(nums, start, mid, end):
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

def sort_and_count(nums, start, end):
    if end - start <= 1:
        return 0
    mid = start + (end - start) // 2
    count = sort_and_count(nums, start, mid)
    count += sort_and_count(nums, mid, end)
    count += count_cross_pairs(nums, start, mid, end)
    merge(nums, start, mid, end)
    return count

class Solution:
    def reversePairs(self, nums):
        return sort_and_count(nums, 0, len(nums))
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().reversePairs, any_order=False)

# 166. Power Set
# https://takeuforward.org/practice/dsa/power-set

# 1 2 3
# f([], 0)
#   f([], 1)
#     f([],2)
#     f([2],2)
#   f([1], 1)

# @code=begin
def build(subset, index, power_set, nums):
    if index == len(nums):
        power_set.append(subset.copy())
        return
    subset.append(nums[index])
    build(subset, index + 1, power_set, nums)
    subset.pop()
    build(subset, index + 1, power_set, nums)

class Solution:
    def powerSet(self, nums):
        power_set = []
        build(subset=[],index=0,power_set=power_set,nums=nums)
        return power_set
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().powerSet, any_order=True)

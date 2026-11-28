# 83. Majority Element-I
# https://takeuforward.org/practice/dsa/majority-element-i

# @code=begin
from itertools import islice
class Solution:
    def majorityElement(self, nums):
        leader = nums[0]
        leader_count = 1
        for num in islice(nums, 1, None):
            if num == leader:
                leader_count += 1
            else:
                leader_count -= 1

            if leader_count == 0:
                leader = num
                leader_count = 1

        return leader
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().majorityElement, any_order=False)

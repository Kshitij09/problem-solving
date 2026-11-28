# 119. Majority Element-II
# https://takeuforward.org/practice/dsa/majority-element-ii

# @code=begin
class Solution:
    def majorityElementTwo(self, nums):
        x, y = None, None
        xc, yc = 0, 0

        for num in nums:
            if x == num:
                xc += 1
            elif y == num:
                yc += 1
            elif xc == 0:
                x, xc = num, 1
            elif yc == 0:
                y, yc = num, 1
            else:
                xc -= 1
                yc -= 1

        req = len(nums) // 3
        xc = nums.count(x)
        yc = nums.count(y)
        if xc > req and yc > req:
            return [x, y]
        if xc > req:
            return [x]
        if yc > req:
            return [y]
        return []
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().majorityElementTwo, any_order=False)

# 21. 3 Sum
# https://takeuforward.org/practice/dsa/3-sum

# -1 -1 -1 2 3
# i 0
# j 2
# k 2
#
# @code=begin
class Solution:
    def threeSum(self, nums: list) -> list[list]:
        nums.sort()
        n = len(nums)
        target = 0
        answers = []

        if n < 3:
            return answers

        for i in range(n):
            if 0 < i < n-2 and nums[i] == nums[i-1]:
                continue

            j = i+1
            k = n-1
            while j < k:
                sum = nums[i] + nums[j] + nums[k]
                if sum == target:
                    answers.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1
                    while j < k and nums[j] == nums[j-1]:
                        j += 1
                    while j < k and nums[k] == nums[k+1]:
                        k -= 1
                elif sum < target:
                    j += 1
                else:
                    k -= 1

        return answers
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().threeSum, any_order=True)

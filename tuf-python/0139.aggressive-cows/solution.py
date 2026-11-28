# 139. Aggressive Cows
# https://takeuforward.org/practice/dsa/aggressive-cows

# k=4
# x - - x x - - x - x x
# o     o       o     o
#
#
#
#
#
# @code=begin
from itertools import islice

def assign_cows(stalls, min_distance):
    if len(stalls) <= 1:
        return len(stalls)
    last = stalls[0]
    assigned = 1
    for curr in islice(stalls, 1, None):
        if curr - last >= min_distance:
            assigned += 1
            last = curr
    return assigned

class Solution:
    def aggressiveCows(self, nums, k):
        n = len(nums)
        assert n >= 2, f"expected n>=2, got {n}"
        stalls = sorted(nums)
        low, high = 1, stalls[n-1] - stalls[0]
        ans = 0
        while low <= high:
            dist = low + (high-low) // 2
            assigned = assign_cows(stalls, dist)
            if assigned >= k:
                ans = dist
                low = dist+1
            else:
                high = dist-1
        return ans
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().aggressiveCows, any_order=False)

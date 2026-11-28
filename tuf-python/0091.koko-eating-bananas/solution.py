# 91. Koko eating bananas
# https://takeuforward.org/practice/dsa/koko-eating-bananas

# @code=begin
def can_finish(piles, rate, max_hours):
    hours_spent = 0
    for pile in piles:
        hours_spent += (pile+rate-1) // rate    # ceil(pile/rate)
        if hours_spent > max_hours:
            return False
    return True

class Solution:
    def minimumRateToEatBananas(self, piles, max_hours):
        low, high = 1, max(piles)
        min_rate = 1
        while low <= high:
            rate = low + (high-low) // 2
            if can_finish(piles, rate, max_hours):
                min_rate = rate
                high = rate - 1
            else:
                low = rate + 1
        return min_rate
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().minimumRateToEatBananas, any_order=False)

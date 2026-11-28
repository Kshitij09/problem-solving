# 27. Median of 2 sorted arrays
# https://takeuforward.org/practice/dsa/median-of-2-sorted-arrays

#
# 1 3 5 8 11 17 27
# 1 5 11 27
#
# 3 8        17
# 7+1 // 2 = 4
# 8+1 // 2 = 4
#
# @code=begin
class Solution:
    def median(self, nums_a, nums_b):
        len_a, len_b = len(nums_a), len(nums_b)
        if len_a > len_b:
            return self.median(nums_b, nums_a)

        total = len_a + len_b
        left_size = (total + 1) // 2 # elements in the left half
        low = max(0, left_size - len_b)
        high = min(left_size, len_a)

        while low <= high:
            cut_a = low + (high - low) // 2
            cut_b = left_size - cut_a

            right_a = nums_a[cut_a] if cut_a < len_a else float("inf")
            right_b = nums_b[cut_b] if cut_b < len_b else float("inf")
            left_a = nums_a[cut_a - 1] if cut_a >= 1 else float("-inf")
            left_b = nums_b[cut_b - 1] if cut_b >= 1 else float("-inf")

            if left_a <= right_b and left_b <= right_a:
                left_max = max(left_a, left_b)
                right_min = min(right_a ,right_b)
                if total % 2 == 0:
                    return (left_max + right_min) / 2
                else:
                    return left_max
            elif left_a > right_b:
                high = cut_a - 1
            else:
                low = cut_a + 1
        raise ValueError("Inputs must be sorted")
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().median, any_order=False)

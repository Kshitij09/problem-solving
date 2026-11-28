# 48. Maximum Product Subarray in an Array
# https://takeuforward.org/practice/dsa/maximum-product-subarray-in-an-array

# @code=begin
class Solution:
    def maxProduct(self, nums):
        product = 1
        max_product = float("-inf")
        for num in nums:
            product *= num
            max_product = max(product, max_product)
            if product == 0: product = 1

        product = 1
        for num in reversed(nums):
            product *= num
            max_product = max(product, max_product)
            if product == 0: product = 1

        return max_product
# @code=end


if __name__ == "__main__":
    # Runs the cases in testcases.txt with ../harness.py. Not submitted.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from harness import run

    # any_order=True when the problem accepts the answer in any order: lists
    # are then compared as multisets, at every level of nesting.
    run(Solution().maxProduct, any_order=False)

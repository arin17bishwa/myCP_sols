from typing import List


class Solution:
    def sortPermutation(self, nums: List[int]) -> int:
        arr = nums
        n = len(arr)
        ans = (1 << 32) - 1
        for idx, ele in enumerate(arr):
            if idx != ele:
                ans &= ele
        return 0 if ans == (1 << 32) - 1 else ans

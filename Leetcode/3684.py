from typing import List


class Solution:
    def maxKDistinct(self, nums: List[int], k: int) -> List[int]:
        arr = nums
        n = len(arr)
        return sorted(set(arr), key=lambda x: -x)[:k]

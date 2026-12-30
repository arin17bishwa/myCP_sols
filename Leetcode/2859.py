from typing import List


class Solution:
    def sumIndicesWithKSetBits(self, nums: List[int], k: int) -> int:
        arr = nums
        n = len(arr)

        return sum((arr[i] if bin(i).count("1") == k else 0 for i in range(n)))

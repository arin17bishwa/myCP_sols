from typing import List


class Solution:
    def sumIndicesWithKSetBits(self, nums: List[int], k: int) -> int:
        arr = nums
        n = len(arr)

        return sum(
            (ele if bin(idx).count("1") == k else 0 for idx, ele in enumerate(arr))
        )

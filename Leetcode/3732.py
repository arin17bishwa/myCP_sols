from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        arr = nums
        n = len(arr)
        a = b = 0

        for i in map(abs, arr):
            if i > a:
                a, b = i, a
            elif i > b:
                b = i
        return a * b * 10**5

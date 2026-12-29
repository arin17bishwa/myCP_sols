from collections import Counter


class Solution:
    def minSubsets(self, arr: list[int]) -> int:
        return max(Counter(arr).values())

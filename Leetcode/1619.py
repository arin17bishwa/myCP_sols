class Solution:
    def trimMean(self, arr: list[int]) -> float:
        n = len(arr)
        arr.sort()
        to_trim = n // 20
        return (sum(arr) - sum(arr[:to_trim]) - sum(arr[-to_trim:])) / (n - 2 * to_trim)

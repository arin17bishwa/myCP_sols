class Solution:
    def pointCounts(self, n: int, intervals: list[list[int]]) -> list[int]:
        ans = [0] * n
        for left, right, cnt in intervals:
            ans[left] += cnt
            if right < n - 1:
                ans[right + 1] -= cnt

        for i in range(1, n):
            ans[i] += ans[i - 1]
        return ans

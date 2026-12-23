from collections import deque


class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        ans: deque[int] = deque([])
        for ele in arr:
            if (not ans) or (ans[0] <= ele):
                ans.appendleft(ele)
            else:
                ans.append(ele)
        return list(ans)

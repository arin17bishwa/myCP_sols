class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        arr = nums
        n = len(arr)
        ans: int = 0
        for mask in range(1 << n):
            curr = 0
            for i in range(n):
                if (1 << i) & mask:
                    curr ^= arr[i]
            ans += curr
        return ans

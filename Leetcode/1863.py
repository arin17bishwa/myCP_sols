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


def main():
    obj = Solution()

    nums = [1, 3]
    # nums = [5, 1, 6]
    # nums = [3, 4, 5, 6, 7, 8]

    ans = obj.subsetXORSum(nums)

    print(ans)


if __name__ == "__main__":
    main()

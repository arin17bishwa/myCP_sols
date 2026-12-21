class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        arr = nums
        total = sum(arr)

        n = len(arr)
        curr = 0
        min_diff = 10**19
        ans = 0

        for idx in range(n - 1):
            curr += arr[idx]
            curr_diff = abs((curr // (idx + 1)) - ((total - curr) // (n - idx - 1)))
            if curr_diff < min_diff:
                ans = idx
                min_diff = curr_diff
        return n - 1 if total // n < min_diff else ans


def main():
    obj = Solution()

    nums = [2, 5, 3, 9, 5, 3]
    nums = [0]
    nums = [0, 0, 0, 0, 0]

    ans = obj.minimumAverageDifference(nums)

    print(ans)


if __name__ == "__main__":
    main()

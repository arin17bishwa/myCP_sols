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


def main():
    obj = Solution()

    n = 5
    arr = [[0, 1, 9], [1, 3, 5], [2, 4, 7]]

    ans = obj.pointCounts(n, arr)

    # print(ans)


if __name__ == "__main__":
    main()

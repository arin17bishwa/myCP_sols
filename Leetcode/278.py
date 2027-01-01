# The isBadVersion API is already defined for you.
def isBadVersion(version: int) -> bool:
    return version == 4


class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo, hi = 1, n
        ans = n

        while lo < hi:
            mid = (lo + hi) >> 1
            is_bad = isBadVersion(mid)

            if is_bad:
                ans = mid
                hi = mid
            else:
                lo = mid + 1
        return ans


def main():
    obj = Solution()

    n = 5

    ans = obj.firstBadVersion(n)

    print(ans)


if __name__ == "__main__":
    main()

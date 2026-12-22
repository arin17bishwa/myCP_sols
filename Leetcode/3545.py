from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq: list[int] = sorted(Counter(s).values())
        return 0 if k>=len(freq) else sum(freq[: len(freq) - k])


def main():
    obj = Solution()

    s = "abc"
    k = 2

    # s = "aabb"
    # k = 2

    # s = "yyyzz"
    # k = 1

    ans = obj.minDeletion(s, k)

    print(ans)


if __name__ == "__main__":
    main()

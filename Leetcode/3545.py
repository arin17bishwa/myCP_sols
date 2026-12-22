from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq: Counter[str] = Counter(s)
        return (
            0
            if k >= len(freq)
            else len(s) - sum(map(lambda x: x[1], freq.most_common(k)))
        )


def main():
    obj = Solution()

    s = "abc"
    k = 2

    s = "aabb"
    k = 2

    s = "yyyzz"
    k = 1

    ans = obj.minDeletion(s, k)

    print(ans)


if __name__ == "__main__":
    main()

class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)

        def shift(c: str, x: int) -> str:
            return chr((ord(c) + x))

        return "".join(
            map(
                lambda idx: s[idx] if idx & 1 == 0 else shift(s[idx - 1], int(s[idx])),
                range(n),
            )
        )


def main():
    obj = Solution()

    s = "a1c1e1"

    ans = obj.replaceDigits(s)

    print(ans)


if __name__ == "__main__":
    main()

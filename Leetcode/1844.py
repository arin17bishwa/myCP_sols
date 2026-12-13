class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)

        def shift(c: str, x: int) -> str:
            return chr((ord(c) + x))

        ans: list[str] = []
        # for idx, ele in enumerate(s):
        #     if idx % 2 == 0:
        #         ans.append(ele)
        #     else:
        #         ans.append(shift(s[idx - 1], int(ele)))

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

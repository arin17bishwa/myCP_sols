class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)

        def shift(c: str, x: int) -> str:
            return chr(97 + ((ord(c) + x - 97) % 26))

        ans: list[str] = []
        for idx, ele in enumerate(s):
            if idx % 2 == 0:
                ans.append(ele)
            else:
                ans.append(shift(s[idx - 1], int(ele)))

        return "".join(ans)


def main():
    obj = Solution()

    s = "a1c1e1"

    ans = obj.replaceDigits(s)

    print(ans)


if __name__ == "__main__":
    main()

class Solution:
    def resultingString(self, s: str) -> str:
        ans = 0
        arr: list[str] = []

        for ch in s:
            if arr and (
                abs(ord(arr[-1]) - ord(ch)) == 1
                or (sorted([arr[-1], ch]) == ["a", "z"])
            ):
                arr.pop()
            else:
                arr.append(ch)

        return "".join(arr)


def main():
    obj = Solution()

    s = "abc"
    # s = "adcb"
    # s = "zadb"

    ans = obj.resultingString(s)

    print(ans)


if __name__ == "__main__":
    main()

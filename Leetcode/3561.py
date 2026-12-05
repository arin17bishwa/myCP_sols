class Solution:
    def resultingString(self, s: str) -> str:
        arr: list[str] = []

        for ch in s:
            if arr:
                diff = abs(ord(arr[-1]) - ord(ch))
                if diff == 1 or diff == 25:
                    arr.pop()
                    continue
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

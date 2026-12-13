class Solution:
    def replaceDigits(self, s: str) -> str:
        return "".join(
            map(
                lambda idx: (
                    s[idx] if idx & 1 == 0 else chr(ord(s[idx - 1]) + int(s[idx]))
                ),
                range(len(s)),
            )
        )


def main():
    obj = Solution()

    s = "a1c1e1"

    ans = obj.replaceDigits(s)

    print(ans)


if __name__ == "__main__":
    main()

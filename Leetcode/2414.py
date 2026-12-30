class Solution:
    def longestContinuousSubstring(self, s: str) -> int:
        n = len(s)
        ans = head = 1
        tail = 0

        while head < n:
            if ord(s[head]) - 1 == ord(s[head - 1]):
                ans = max(ans, head - tail + 1)
            else:
                tail = head
            head += 1

        return ans


def main():
    obj = Solution()

    s = "abacaba"

    # s = "abcde"

    # s="yrpjofyzubfsiypfre"

    ans = obj.longestContinuousSubstring(s)

    print(ans)


if __name__ == "__main__":
    main()

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        curr = ""

        for word in words:
            curr += word
            if curr == s:
                return True
        return False


def main():
    obj = Solution()

    s = "iloveleetcode"
    words = ["i", "love", "leetcode", "apples"]

    s = "iloveleetcode"
    words = ["apples", "i", "love", "leetcode"]

    ans = obj.isPrefixString(s, words)

    print(ans)


if __name__ == "__main__":
    main()

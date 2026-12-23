class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        it = iter(words)
        curr_word = next(it)
        i = j = 0
        n = len(s)
        m = len(curr_word)

        while i < n and j < m:
            if s[i] != curr_word[j]:
                return False
            i += 1
            j += 1
            if j == m:
                try:
                    curr_word = next(it)
                except StopIteration:
                    j=0
                    break
                j = 0
                m = len(curr_word)
        return i == n and j==0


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

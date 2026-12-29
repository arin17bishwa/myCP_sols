from collections import deque


class Solution:
    def isValid(self, s: str) -> bool:
        n = len(s)

        closers = {
            ")": "(",
            "}": "{",
            "]": "[",
        }

        st = deque([])

        for ch in s:
            if ch not in closers:
                st.append(ch)
            else:
                if not st or st[-1] != closers[ch]:
                    return False
                else:
                    st.pop()

        return len(st) == 0

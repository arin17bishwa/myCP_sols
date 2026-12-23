from collections import deque


class Solution:
    def resultingString(self, s: str) -> str:
        arr: deque[str] = deque([])

        for ch in s:
            if arr:
                diff = abs(ord(arr[-1]) - ord(ch))
                if diff == 1 or diff == 25:
                    arr.pop()
                    continue
            arr.append(ch)

        return "".join(arr)

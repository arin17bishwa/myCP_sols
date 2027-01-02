class Solution:
    def secondHighest(self, s: str) -> int:
        digits = [0] * 10

        for ch in s:
            if ch.isdigit():
                digits[int(ch)] = 1
        pos = 0

        for i in range(9, -1, -1):
            if digits[i]:
                pos += 1
            if pos == 2:
                return i

        return -1

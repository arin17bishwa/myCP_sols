from collections import defaultdict


class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        arr = bills
        n = len(arr)
        changes = defaultdict(int)

        for bill in arr:
            changes[bill] += 1
            required_change = bill - 5
            for valid_change in (20, 10, 5):
                changes_used = min(
                    changes[valid_change], required_change // valid_change
                )
                required_change -= changes_used * valid_change
                changes[valid_change] -= changes_used
            if required_change:
                return False
        return True

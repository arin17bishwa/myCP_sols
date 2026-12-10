class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        arr = nums
        n = len(arr)
        index_mapping: dict[int, int] = {arr[i]: i for i in range(n)}

        for before, after in operations:
            index_mapping[after] = index_mapping[before]
            index_mapping.pop(before)

        for ele, idx in index_mapping.items():
            arr[idx] = ele

        return arr

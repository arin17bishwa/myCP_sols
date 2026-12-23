import heapq


class Solution:
    def longestEqualK(self, arr: list[int], k: int) -> int:
        mx_heap: list[list[int]] = [[-arr[0], 0]]
        ans = 1
        tail = 0
        n = len(arr)
        curr_sum: int = arr[0]
        for head in range(1, n):
            while mx_heap and mx_heap[0][1] < tail:
                heapq.heappop(mx_heap)
            heapq.heappush(mx_heap, [-arr[head], head])
            mx, _ = mx_heap[0]
            mx = -mx
            curr_sum += arr[head]
            req_sum = mx * (head - tail + 1)

            while req_sum - curr_sum > k:
                while mx_heap and mx_heap[0][1] <= tail:
                    heapq.heappop(mx_heap)
                mx, _ = mx_heap[0]
                mx = -mx
                curr_sum -= arr[tail]
                tail += 1
                req_sum = mx * (head - tail + 1)
            ans = max(head - tail + 1, ans)

        return ans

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
            # print(tail, head, curr_sum)
            ans = max(head - tail + 1, ans)

        return ans


def main():
    obj = Solution()

    arr = [2, 4, 8, 5, 9, 6]
    k = 6

    arr = [2, 2, 4]
    k = 10

    arr = [1, 2, 3, 4]
    k = 2

    ans = obj.longestEqualK(arr, k)

    # print(ans)


if __name__ == "__main__":
    main()

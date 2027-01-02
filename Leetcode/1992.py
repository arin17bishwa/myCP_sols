from collections import defaultdict


class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        dirs: tuple[tuple[int, int], ...] = ((0, 1), (1, 0))

        def dfs(x: int, y: int, farm_number: int) -> None:
            if not (0 <= x < m and 0 <= y < n) or seen[x][y] or land[x][y] != 1:
                return
            top_edges[farm_number] = min(top_edges[farm_number], (x, y))
            bottom_edges[farm_number] = max(bottom_edges[farm_number], (x, y))
            seen[x][y] = 1

            for dx, dy in dirs:
                _x, _y = x + dx, y + dy
                dfs(_x, _y, farm_number)
            return

        top_edges: defaultdict[int, tuple[int, int]] = defaultdict(
            lambda: (10**6, 10**6)
        )
        bottom_edges: defaultdict[int, tuple[int, int]] = defaultdict(lambda: (0, 0))
        m, n = len(land), len(land[0])
        seen = [[0] * n for _ in range(m)]
        it = iter(range(10**6))

        for i in range(m):
            for j in range(n):
                if not seen[i][j] and land[i][j] == 1:
                    dfs(i, j, next(it))

        ans: list[list[int]] = []

        for k in top_edges:
            r1, c1 = top_edges[k]
            r2, c2 = bottom_edges[k]
            ans.append([r1, c1, r2, c2])

        return ans


def main():
    obj = Solution()

    land = [[1, 0, 0], [0, 1, 1], [0, 1, 1]]
    land = [[1, 1], [1, 1]]
    land = [[0]]

    ans = obj.findFarmland(land)

    print(ans)


if __name__ == "__main__":
    main()

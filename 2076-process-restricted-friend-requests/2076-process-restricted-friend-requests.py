# class Solution:
#     def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        

class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(rx: int, ry: int) -> None:
            if rank[rx] < rank[ry]:
                rx, ry = ry, rx
            parent[ry] = rx
            if rank[rx] == rank[ry]:
                rank[rx] += 1

        result = []
        for u, v in requests:
            ru, rv = find(u), find(v)
            if ru == rv:
                result.append(True)
                continue

            valid = True
            for x, y in restrictions:
                rx, ry = find(x), find(y)
                if (ru == rx and rv == ry) or (ru == ry and rv == rx):
                    valid = False
                    break

            if valid:
                union(ru, rv)
                result.append(True)
            else:
                result.append(False)

        return result
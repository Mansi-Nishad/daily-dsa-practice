from typing import List
class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:

        parent = list(range(n))
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            ra = find(a)
            rb = find(b)

            if ra == rb:
                return

            if size[ra] < size[rb]:
                ra, rb = rb, ra

            parent[rb] = ra
            size[ra] += size[rb]

        result = []

        for u, v in requests:
            ru = find(u)
            rv = find(v)

            allowed = True

            for a, b in restrictions:
                ra = find(a)
                rb = find(b)

                if (ra == ru and rb == rv) or (ra == rv and rb == ru):
                    allowed = False
                    break

            result.append(allowed)

            if allowed:
                union(u, v)

        return result

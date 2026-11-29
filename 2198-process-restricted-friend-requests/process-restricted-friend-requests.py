
class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:

        parent = list(range(n))
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rx = find(x)
            ry = find(y)

            if rx == ry:
                return

            if size[rx] < size[ry]:
                rx, ry = ry, rx

            parent[ry] = rx
            size[rx] += size[ry]

        result = []

        for u, v in requests:

            ru = find(u)
            rv = find(v)

            if ru == rv:
                result.append(True)
                continue

            allowed = True

            for x, y in restrictions:
                rx = find(x)
                ry = find(y)

                if (ru == rx and rv == ry) or (ru == ry and rv == rx):
                    allowed = False
                    break

            if allowed:
                union(u, v)
                result.append(True)
            else:
                result.append(False)

        return result


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        # Find with path compression
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        # Union by rank
        def union(x, y):
            px = find(x)
            py = find(y)

            if px == py:
                return

            if rank[px] < rank[py]:
                parent[px] = py
            elif rank[px] > rank[py]:
                parent[py] = px
            else:
                parent[py] = px
                rank[px] += 1

        # Step 1: Connect all swappable indices
        for a, b in pairs:
            union(a, b)

        # Step 2: Group indices by connected component
        from collections import defaultdict

        groups = defaultdict(list)

        for i in range(n):
            root = find(i)
            groups[root].append(i)

        # Step 3: Sort characters within each component
        result = list(s)

        for indices in groups.values():
            chars = sorted(result[i] for i in indices)

            # Assign smallest characters to smallest indices
            for i, ch in zip(sorted(indices), chars):
                result[i] = ch

        return ''.join(result)

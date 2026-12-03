
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int],
                  beforeItems: list[list[int]]) -> list[int]:

        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Graphs and indegrees
        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Build dependency graphs
        for i in range(n):
            for prev in beforeItems[i]:

                if group[i] == group[prev]:
                    # Dependency within the same group
                    item_graph[prev].append(i)
                    item_indegree[i] += 1

                else:
                    # Dependency between different groups
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sorting using Kahn's algorithm
        def topo_sort(graph, indegree, size):

            q = deque(i for i in range(size) if indegree[i] == 0)
            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            return result if len(result) == size else []

        # 1. Sort groups
        sorted_groups = topo_sort(
            group_graph, group_indegree, m
        )

        if not sorted_groups:
            return []

        # 2. Sort items
        sorted_items = topo_sort(
            item_graph, item_indegree, n
        )

        if not sorted_items:
            return []

        # Group items according to their topological order
        group_items = defaultdict(list)

        for item in sorted_items:
            group_items[group[item]].append(item)

        # Combine groups in topological order
        answer = []

        for g in sorted_groups:
            answer.extend(group_items[g])

        return answer

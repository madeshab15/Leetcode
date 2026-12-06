
class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        # Build directed graph
        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        # Find starting node
        start = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        # Hierholzer's algorithm
        result = []

        def dfs(node):
            while graph[node]:
                next_node = graph[node].pop()
                dfs(next_node)

            result.append(node)

        dfs(start)

        result.reverse()

        # Convert node sequence into pairs
        answer = []

        for i in range(len(result) - 1):
            answer.append([result[i], result[i + 1]])

        return answer

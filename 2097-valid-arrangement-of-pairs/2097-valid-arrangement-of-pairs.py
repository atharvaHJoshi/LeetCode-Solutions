from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        out_deg = defaultdict(int)
        in_deg = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1

        # Find the start node: out_deg - in_deg == 1 for an Eulerian path,
        # otherwise any node with outgoing edges for an Eulerian circuit.
        start_node = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start_node = node
                break

        # Iterative Hierholzer's algorithm to avoid RecursionError on up to 10^5 edges
        path = []
        stack = [start_node]

        while stack:
            curr = stack[-1]
            if adj[curr]:
                stack.append(adj[curr].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]


from collections import deque
import copy
from typing import List

class Solution:
    def bfsofGraph(self, V: int, adj: List[List[int]], start: int = 0) -> List[int]:
        visited: List[bool] = [False] * V
        bfs_order: List[int] = []

        def bfs_util(s: int) -> None:
            queue: deque[int] = deque([s])
            visited[s] = True
            while queue:
                node: int = queue.popleft()
                bfs_order.append(node)
                for neighbor in adj[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        queue.append(neighbor)

        # Run BFS from the given start node
        bfs_util(start)

        # Handle disconnected graphs
        for i in range(V):
            if not visited[i]:
                bfs_util(i)

        return bfs_order


def addEdge(adj: List[List[int]], u: int, v: int) -> None:
    adj[u].append(v)
    adj[v].append(u)


def printAns(ans: List[int]) -> None:
    print(" ".join(map(str, ans)))


if __name__ == "__main__":
    V: int = int(input("Enter number of vertices: "))
    E: int = int(input("Enter number of edges: "))

    adj: List[List[int]] = [[] for _ in range(V)]

    print("Enter edges (u v):")
    for _ in range(E):
        u, v = map(int, input().split())
        addEdge(adj, u, v)

    def_adj = copy.deepcopy(adj)

    start: int = int(input("Enter start node: "))

    obj = Solution()
    ans: List[int] = obj.bfsofGraph(V, def_adj, start)
    print("BFS Traversal:", end=" ")
    printAns(ans)
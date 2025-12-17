import copy
class Solution:
    def dfsGraph(self, V:int, adj:list[list[int]],start:int) -> list[int]:
        visited: list[bool] = [False] * V
        def_order: list[int] = []
        
        def dfs_util(s:int) -> None:
            visited[s] = True
            def_order.append(s)
            for neighbor in adj[s]:
                if not visited[neighbor]:
                    dfs_util(neighbor)


        dfs_util(start)
        for i in range(V):
            if not visited[i]:
                dfs_util(i)

        return def_order

def addEdge(adj: list[list[int]], u:int,v:int) -> None:
    adj[u].append(v)
    adj[v].append(u)

def printAns(ans: list[int]) -> None:
    print(" ".join(map(str,ans)))    

if __name__ =="__main__":
    V:int = int(input("enter the number of the vertices"))
    E:int  = int(input("enter the numbewr of the edges"))
    adj:list[list[int]] = [[] for _ in range(V)]

    print("enter the edges in the order of the u and v:")
    for _ in range(E):
        u,v =map(int,input().split())
        addEdge(adj,u,v)
    def_adj = copy.deepcopy(adj)
    start:int = int(input("enter the starting point for the dfs traversal"))
    obj = Solution()
    ans:list[int] = obj.dfsGraph(V, def_adj, start)
    print("the dfs traversal of the graph is as follows:")
    printAns(ans)    
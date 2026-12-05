class Graph:
    def __init__(self,n):
        self.n=n
        self.adj=[[]*n for i in range(n)]
    
    def edge(self,x,y):
        self.adj[x].append(y)
        self.adj[y].append(x)
    
    def bfs_traversal(self,source):
        visited = [False] * self.n
        result = []
        q=[]
        q.append(source)
        visited[source] = True
        while len(q) > 0:
            e1=q[0]
            q.pop(0)
            result.append(e1)
            for i in self.adj[e1]:
                if visited[i] == False:
                    visited[i] = True
                    q.append(i)
        return result
    
    def dfs_utility(self,source,visited,result):
        result.append(source)
        visited[source] = True
        for i in self.adj[source]:
            if visited[i] == False:
                self.dfs_utility(i,visited,result)
            

    def dfs_traversal(self,source):
        visited = [False] * self.n
        result=[]
        self.dfs_utility(source,visited,result)
        return result
    
    def is_cycle(self,source,visited,parent):
        visited.add(source)
        for neigh in self.adj[source]:
            if neigh not in visited:
                if self.is_cycle(neigh,visited,source):
                    return True
            elif neigh != parent:
                return True
        return False

    
g=Graph(5)
g.edge(0,1)
g.edge(0,2)
g.edge(1,3)
g.edge(2,4)
visited=set()

print(g.bfs_traversal(0))
print(g.dfs_traversal(0))
print(g.is_cycle(0,visited,0))

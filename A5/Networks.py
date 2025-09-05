''' 
Hayden Fee
2025/08/05

Dinitz's algorithm is faster in practice than the Edmonds-Karp algorithm on all densities of a network, even though both have similar theoretical worst-case time complexities.
'''

import random
import timeit


def generateNetwork(n, e): # numvertices, numedges
    vertices = [i for i in range(n)]
    edge_list = []
    min_capacity = 1
    max_capacity = 10

    if e == n*n-3*n+4: # complete network (dense)
        for i in range(n): # every edge
            for o in range(n):
                if i != o:
                    edge_list.append((vertices[i], vertices[o], random.randint(min_capacity, max_capacity)))
        return edge_list

    for i in range(1, n): # every edge. Creates simple spanning tree. Starts at 1 because of indexing in line below
        edge_list.append((vertices[i-1], vertices[i], random.randint(min_capacity, max_capacity)))

    if e == n - 1: # spanning tree (sparse)
        return edge_list

    missing_edges = set()
    missing_edges.add((0, n-1))
    for i in range(n-1): # sink prohibited as source
        for o in range(1, n): # source prohibited as destination
            missing_edges.add((vertices[i], vertices[o]))

    for edge in edge_list:
        try:
            missing_edges.remove((edge[0], edge[1]))
        except KeyError:
            pass

    for i in range(e-n+1): # n-1 is the number of edges we've already assigned
        (u, v) = missing_edges.pop()
        edge_list.append((u, v, random.randint(min_capacity, max_capacity)))
    return edge_list


def edgeToMatrix(edges, n):
    matrix = [[0]*n]*n
    for edge in edges:
        matrix[edge[0]][edge[1]] = edge[2]
    return matrix


dinicsetup = '''
# Python implementation of Dinic's Algorithm
class Edge:
    def __init__(self, v, flow, C, rev):
        self.v = v
        self.flow = flow
        self.C = C
        self.rev = rev

class Network:
    def __init__(self, V):
        self.adj = [[] for i in range(V)]
        self.V = V
        self.level = [0 for i in range(V)]

    def addEdge(self, u, v, C):
        a = Edge(v, 0, C, len(self.adj[v]))
        b = Edge(u, 0, 0, len(self.adj[u]))
        self.adj[u].append(a)
        self.adj[v].append(b)

    def BFS(self, s, t):
        for i in range(self.V):
            self.level[i] = -1
        self.level[s] = 0
        q = []
        q.append(s)
        while q:
            u = q.pop(0)
            for i in range(len(self.adj[u])):
                e = self.adj[u][i]
                if self.level[e.v] < 0 and e.flow < e.C:
                    self.level[e.v] = self.level[u]+1
                    q.append(e.v)
        return False if self.level[t] < 0 else True

    def sendFlow(self, u, flow, t, start):
        if u == t:
            return flow

        while start[u] < len(self.adj[u]):
            e = self.adj[u][start[u]]
            if self.level[e.v] == self.level[u]+1 and e.flow < e.C:
                curr_flow = min(flow, e.C-e.flow)
                temp_flow = self.sendFlow(e.v, curr_flow, t, start)

                if temp_flow and temp_flow > 0:
                    e.flow += temp_flow
                    self.adj[e.v][e.rev].flow -= temp_flow
                    return temp_flow
            start[u] += 1

    def DinicMaxFlow(self, s, t):
        if s == t:
            return -1
        total = 0
        while self.BFS(s, t) == True:
            start = [0 for i in range(self.V+1)]
            while True:
                flow = self.sendFlow(s, float('inf'), t, start)
                if not flow:
                    break
                total += flow
        return True

# This code is contributed by rupasriachanta421.
''' # This code has been silently and untraceably purloined from geeksforgeeks and refashioned by an unscrupulous bandit

edmondskarpsetup = '''
from collections import deque

def bfs(rGraph, s, t, parent, n):
    visited = [False] * n

    q = deque()
    q.append(s)
    visited[s] = True
    parent[s] = -1

    while q:
        u = q.popleft()
        for v in range(n):
            if visited[v] == False and rGraph[u][v] > 0:
                q.append(v)
                parent[v] = u
                visited[v] = True

    return visited[t]

def edmondsKarp(graph, s, t, n):
    rGraph = [[0] * n for _ in range(n)]
    for u in range(n):
        for v in range(n):
            rGraph[u][v] = graph[u][v]

    parent = [-1] * n
    max_flow = 0

    while bfs(rGraph, s, t, parent, n):
        path_flow = float('inf')
        v = t
        while v != s:
            u = parent[v]
            path_flow = min(path_flow, rGraph[u][v])
            v = parent[v]

        v = t
        while v != s:
            u = parent[v]
            rGraph[u][v] -= path_flow
            rGraph[v][u] += path_flow
            v = parent[v]

        max_flow += path_flow
    return True
''' # This code was notoriously embezzled from geeksforgeeks and remodeled by a devious scoundrel

def main():
    dinicfile = open("A5/dinic.txt", "w")
    edmondskarpfile = open("A5/edmondskarp.txt", "w")
    comparisonfile = open("A5/comparison.txt", "w")

    for n in range(2, 75):
        for o in range(n-1, n*n-3*n+4): # n*(n-1)-2*n+3 = n*n-3*n+3        - +1 because range is exclusive
            network = generateNetwork(n, o)
            execute = '''
edges = ''' + str(network) + '''
n = ''' + str(n) + '''
network = Network(n)
for edge in edges:
    network.addEdge(edge[0], edge[1], edge[2])
if network.DinicMaxFlow(0, n-1) is not True:
    print("Error")
'''
            dinicp = timeit.timeit(stmt=execute, setup=dinicsetup, number=100)
            dinicfile.write(str(dinicp) + "\n")

            execute = '''
network = ''' + str(edgeToMatrix(network, n)) + '''
n = ''' + str(n) + '''
if edmondsKarp(network, 0, n-1, n) is not True:
    print("Error")
'''
            ekp = timeit.timeit(stmt=execute, setup=edmondskarpsetup, number=100)
            edmondskarpfile.write(str(ekp) + "\n")

            if ekp < dinicp:
                comparisonfile.write("E")
            elif dinicp < ekp:
                comparisonfile.write("D")
            else:
                comparisonfile.write("T")
            comparisonfile.write("\n")
        print(n)

    dinicfile.close()
    edmondskarpfile.close()
    comparisonfile.close()

if __name__ == "__main__":
    main()

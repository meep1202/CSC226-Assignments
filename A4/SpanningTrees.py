''' 
Hayden Fee
2025/07/18
Investigating if totalweight(Mu) <= totalweight(T), where Mu is minimum cost path rooted at u, and T is minimum weight spanning tree

Random Test Generation:
1. Make spanning tree to ensure there's actually a solution
2. Generate non-duplicate edges nlogn times (n-1 edges is spanning tree, n(n-1)/2 edges is complete graph. nlogn is good midway (for larger n))



Test EVERY possible case in a certain range. E.g. 3 nodes 2 edges. 3 nodes 3 edges. 4 nodes 3 edges. 4 nodes 4 edges. 4 nodes 5 edges. 5 nodes 6 edges

Removed negative weights because undirected graph causes any negatively weighted edge to become a negative cycle
'''

import random
import math
import heapq


def generateGraph(n, e): # numvertices, numedges
    vertices = [i for i in range(n)]
    edge_list = []
    min_weight = 50
    max_weight = 50

    if e == n*(n-1)/2: # complete graph (dense)
        for i in range(n): # every edge
            for o in range(i, n): # prevents two-way edges
                weight = random.randint(min_weight, max_weight)
                edge_list.append((vertices[i], vertices[o], weight))
                edge_list.append((vertices[o], vertices[i], weight))
        return edge_list

    for i in range(1, n): # every edge. Creates simple spanning tree
        weight = random.randint(min_weight, max_weight)
        edge_list.append((vertices[i-1], vertices[i], weight))
        edge_list.append((vertices[i], vertices[i-1], weight))

    if e == n - 1: # spanning tree (sparse)
        return edge_list
    
    #edge_set = set()
    missing_edges = set()
    for i in range(n): # every edge
        for o in range(i, n): # prevents two-way edges
            missing_edges.add((vertices[i], vertices[o]))

    for edge in edge_list:
        try:
            missing_edges.remove((edge[0], edge[1]))
        except KeyError:
            pass

    #for edge in edge_list:
        #edge_set.add((min(edge[0], edge[1]), max(edge[0], edge[1])))

    for i in range(e-n+1): # n-1 is the number of edges we've already assigned
        '''
        u = random.randint(0, n-1)
        v = random.randint(0, n-1)
        while (min(u, v), max(u, v)) in edge_set or u == v:
            u = random.randint(0, n-1)
            v = random.randint(0, n-1)
        '''
        (u, v) = missing_edges.pop()
        #edge_set.add((min(u, v), max(u, v)))
        weight = random.randint(min_weight, max_weight)
        edge_list.append((u, v, weight))
        edge_list.append((v, u, weight))
    return edge_list


def jarnik(adjacency, n):
    pq = []  # Priority queue to store vertices that are being processed

    key = [float('inf')]*n  # Create a list for keys and initialize all keys as infinite (INF)
    parent = [-1]*n         # To store the parent array which, in turn, stores MST
    in_mst = [False]*n      # To keep track of vertices included in MST

    # Insert source into the priority queue and initialize its key as 0
    heapq.heappush(pq, (0, 0))
    key[0] = 0

    while pq:
        u = heapq.heappop(pq)[1]

        if in_mst[u]:
            continue
        in_mst[u] = True

        for v, weight in adjacency[u]:
            if not in_mst[v] and key[v] > weight:
                key[v] = weight
                heapq.heappush(pq, (key[v], v))
                parent[v] = u
    return sum(key)


def edgeToAdjacency(edge_list):
    adj_list = {}
    for u, v, w in edge_list:
        if u not in adj_list:
            adj_list[u] = [(v, w)]
        else:
            adj_list[u].append((v, w))
        if v not in adj_list:
            adj_list[v] = [(u, w)]
        else:
            adj_list[v].append((u, w))
    return adj_list


def bellmanFord(num_vertices, edges, start_vertex):
    costs = [float('inf')] * num_vertices
    costs[start_vertex] = 0
    costtoparent = [0]*num_vertices

    for i in range(1, num_vertices+1):
        for edge in edges:
            if costs[edge[0]] + edge[2] < costs[edge[1]]:
                costs[edge[1]] = costs[edge[0]] + edge[2]
                costtoparent[edge[1]] = edge[2]
    return sum(costtoparent)


def main():
    validationfile = open("validation.txt", "w")
    #validationfile = open("validation2.txt", "w")
    #validationfile = open("validation3.txt", "w")
    #for numnodes in range(2, 101): # only made it past 85
    for numnodes in range(2, 51):
        for o in range(numnodes-1, int(numnodes*(numnodes-1)/2)):
            graph = generateGraph(numnodes, o)
            costMu = 0
            for i in range(numnodes):
                costMu += bellmanFord(numnodes, graph, i)
            costMu /= numnodes
            adjacency = edgeToAdjacency(graph)
            costT = jarnik(adjacency, numnodes)
            if costMu > 2*costT:
                validationfile.write("Exception\n")
        validationfile.write(str(numnodes) + "\n")
    validationfile.close()

if __name__ == "__main__":
    main()

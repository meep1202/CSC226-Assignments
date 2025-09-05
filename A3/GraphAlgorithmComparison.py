''' 
Hayden Fee
2025/06/16
Comparing Jarnik and Boruvka's algorithms to Kruskal's algorithm

n = 50 because it pleases me
Assuming ideal inputs for each algorithm (without counting time to convert).
    Adjacency list for Jarnik (https://en.wikipedia.org/wiki/Prim%27s_algorithm),
    Edge list for Boruvka (https://en.wikipedia.org/wiki/Bor%C5%AFvka%27s_algorithm),
    Sorted Edge list for Kruskal (https://en.wikipedia.org/wiki/Kruskal%27s_algorithm)

https://www.geeksforgeeks.org/dsa/prims-algorithm-in-python/

performance depends primarily on the input. so I tried to vary input
performance could potentially be better depending on implementation of individual algorithms

Please forgive me for using camel case, snake case, and potentially my own case inventions. Variety is the spice of life

Random Test Generation:
1. Make spanning tree to ensure there's actually a solution
2. Generate non-duplicate edges nlogn times (n-1 edges is spanning tree, n(n-1)/2 edges is complete graph. nlogn is good midway (for larger n))
'''

import timeit
import random
import math


jarnikSetup = '''
import heapq


def jarnik(adjacency, n):
    pq = []  # Priority queue to store vertices that are being processed

    key = [float('inf')]*n  # Create a list for keys and initialize all keys as infinite (INF)
    parent = [-1]*n         # To store the parent array which, in turn, stores MST
    in_mst = [False]*n      # To keep track of vertices included in MST

    # Insert source into the priority queue and initialize its key as 0
    heapq.heappush(pq, (0, 0))
    key[0] = 0

    # Loop until the priority queue becomes empty
    while pq:
        # The first vertex in the pair is the minimum key vertex
        # Extract it from the priority queue
        # The vertex label is stored in the second of the pair
        u = heapq.heappop(pq)[1]

        # Different key values for the same vertex may exist in the priority queue.
        # The one with the least key value is always processed first.
        # Therefore, ignore the rest.
        if in_mst[u]:
            continue

        in_mst[u] = True  # Include the vertex in MST

        # Iterate through all adjacent vertices of a vertex
        for v, weight in adjacency[u]:
            # If v is not in MST and the weight of (u, v) is smaller than the current key of v
            if not in_mst[v] and key[v] > weight:
                # Update the key of v
                key[v] = weight
                heapq.heappush(pq, (key[v], v))
                parent[v] = u
    return True
''' # ruthlessly and shamelessly pirated from geeksforgeeks and refactored to fit my implementation

boruvkaSetup = '''
class UF:
    def find(self, element):
        if self.parent[element] != element:
            self.parent[element] = self.find(self.parent[element])
        return self.parent[element]

    def union(self, element1, element2):
        root1 = self.find(element1)
        root2 = self.find(element2)

        if root1 == root2:
            return
        elif self.size[root1] < self.size[root2]:
            self.parent[root1] = root2
            self.size[root2] += self.size[root1]
        else:
            self.parent[root2] = root1
            self.size[root1] += self.size[root2]

    def __init__(self, num_elements):
        self.parent = []
        self.size = [1]*num_elements

        for element in range(num_elements):
            self.parent.append(element)

def boruvka(edges, n):
    uf = UF(n)

    num_of_trees = n

    mst_edges = []

    while num_of_trees > 1:
        cheapest = [-1]*(n)

        for u, v, w in edges:
            set1 = uf.find(u)
            set2 = uf.find(v)

            if set1 != set2:
                if cheapest[set1] == -1 or cheapest[set1][2] > w:
                    cheapest[set1] = [u, v, w]

                if cheapest[set2] == -1 or cheapest[set2][2] > w:
                    cheapest[set2] = [u, v, w]

        for node in range(n):
            if cheapest[node] != -1:
                u, v, w = cheapest[node]
                set1 = uf.find(u)
                set2 = uf.find(v)

                if set1 != set2:
                    uf.union(u, v)
                    num_of_trees -= 1
                    mst_edges.append([u, v, w])
    return True
''' # Code gently and caringly abducted from geeksforgeeks and refactored by yours truly
# Graph class replaced by class from lab 6 B03

kruskalSetup = '''
class UF:
    def find(self, element):
        if self.parent[element] != element:
            self.parent[element] = self.find(self.parent[element])
        return self.parent[element]

    def union(self, element1, element2):
        root1 = self.find(element1)
        root2 = self.find(element2)

        if root1 == root2:
            return
        elif self.size[root1] < self.size[root2]:
            self.parent[root1] = root2
            self.size[root2] += self.size[root1]
        else:
            self.parent[root2] = root1
            self.size[root1] += self.size[root2]

    def __init__(self, num_elements):
        self.parent = []
        self.size = []

        for element in range(num_elements):
            self.parent.append(element)
            self.size.append(1)

def kruskal(edges, n):
    uf = UF(n)
    for u, v, w in edges:
        if uf.find(u) != uf.find(v):
            uf.union(u, v)
    return True
''' # Union Find code taken from lab 6 section B03

def generateGraph(n, e): # numvertices, numedges
    vertices = [i for i in range(n)]
    edge_list = []
    max_weight = 50

    if e == n*(n-1)/2: # complete graph (dense)
        for i in range(n): # every edge
            for o in range(i, n): # prevents two-way edges
                edge_list.append((vertices[i], vertices[o], random.randint(1, max_weight)))
        return edge_list

    for i in range(1, n): # every edge. Creates simple spanning tree
        edge_list.append((vertices[i-1], vertices[i], random.randint(1, max_weight)))

    if e == n - 1: # spanning tree (sparse)
        return edge_list

    for i in range(e-n+1): # 49 is the number of edges we've already assigned
        u = random.randint(0, n-1)
        v = random.randint(0, n-1)
        while any((edge[0] == u and edge[1] == v) or (edge[1] == u and edge[0] == v) for edge in edge_list):
            u = random.randint(0, n-1)
            v = random.randint(0, n-1)
        weight = random.randint(1, max_weight)
        edge_list.append((u, v, weight))
    return edge_list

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


def main():
    numnodes = 2500
    jarnikFile = open("jarnik.txt", "w") # Open Files
    boruvkaFile = open("boruvka.txt", "w")
    kruskalFile = open("kruskal.txt", "w")

    for i in range(1):
        #rando = generateGraph(numnodes, round(numnodes*math.log(numnodes, 2))) # random middling graph (middling meaning between sparse and dense)
        #rando = generateGraph(numnodes, numnodes-1) # spanning tree
        rando = generateGraph(numnodes, round(numnodes*(numnodes-1)/2)) # complete graph
        sortedrando = sorted(rando, key=lambda x: x[2])
        adjacencyrando = edgeToAdjacency(rando)
        execute = '''
rando = ''' + str(adjacencyrando) + '''
n = ''' + str(numnodes) + '''
if jarnik(rando, n) is not True:
    print("Error")
''' # Set code to be executed every iteration
        jarnikFile.write(str(timeit.timeit(stmt=execute, setup=jarnikSetup, number=10000)) + "\n") # Write to file
        
        execute = '''
rando = ''' + str(rando) + '''
n = ''' + str(numnodes) + '''
if boruvka(rando, n) is not True:
    print("Error")
''' # Set code to be executed every iteration
        boruvkaFile.write(str(timeit.timeit(stmt=execute, setup=boruvkaSetup, number=10000)) + "\n") # Write to file

        execute = '''
rando = ''' + str(sortedrando) + '''
n = ''' + str(numnodes) + '''
if kruskal(rando, n) is not True:
    print("Error")
''' # Set code to be executed every iteration
        kruskalFile.write(str(timeit.timeit(stmt=execute, setup=kruskalSetup, number=10000)) + "\n") # Write to file

    jarnikFile.close()
    boruvkaFile.close()
    kruskalFile.close()
    

if __name__ == "__main__":
    main()

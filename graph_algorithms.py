from collections import defaultdict
import heapq

def build_graph(edges):
    graph = defaultdict(list)
    for edge in edges:
        a, b, w = edge['from'], edge['to'], edge['weight']
        graph[a].append((b, w))
        graph[b].append((a, w))  # Undirected
    return graph

def prim_mst(graph):
    start_node = next(iter(graph))
    visited = set()
    min_heap = [(0, start_node, None)]
    mst = []
    total_cost = 0

    while min_heap:
        cost, node, parent = heapq.heappop(min_heap)
        if node in visited:
            continue
        visited.add(node)
        if parent:
            mst.append({'from': parent, 'to': node, 'weight': cost})
            total_cost += cost
        for neighbor, weight in graph[node]:
            if neighbor not in visited:
                heapq.heappush(min_heap, (weight, neighbor, node))

    return mst, total_cost

def dfs(graph):
    visited = set()
    nodes = list(graph.keys())

    def explore(v):
        visited.add(v)
        for neighbor, _ in graph[v]:
            if neighbor not in visited:
                explore(neighbor)

    if nodes:
        explore(nodes[0])
    return len(visited) == len(nodes)

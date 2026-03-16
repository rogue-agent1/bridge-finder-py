#!/usr/bin/env python3
"""Bridge and articulation point finder via DFS."""

def find_bridges_ap(n, adj):
    disc = [-1]*n; low = [0]*n; parent = [-1]*n
    bridges = []; aps = set(); timer = [0]
    def dfs(u):
        disc[u] = low[u] = timer[0]; timer[0] += 1; children = 0
        for v in adj[u]:
            if disc[v] == -1:
                children += 1; parent[v] = u; dfs(v)
                low[u] = min(low[u], low[v])
                if parent[u] == -1 and children > 1: aps.add(u)
                if parent[u] != -1 and low[v] >= disc[u]: aps.add(u)
                if low[v] > disc[u]: bridges.append((u, v))
            elif v != parent[u]:
                low[u] = min(low[u], disc[v])
    for i in range(n):
        if disc[i] == -1: dfs(i)
    return bridges, aps

def main():
    adj = [[1,2],[0,2],[0,1,3],[2,4],[3]]
    b, ap = find_bridges_ap(5, adj)
    print(f"Bridges: {b}, APs: {ap}")

if __name__ == "__main__": main()

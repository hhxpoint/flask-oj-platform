import zipfile, random, os, heapq

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

def solve():
    n, m, k, t = random.randint(5, 20), random.randint(10, 30), 2, 1
    adj = [[] for _ in range(n+1)]
    for _ in range(m):
        u, v, w = random.randint(1, n), random.randint(1, n), random.randint(1, 100)
        if u != v: adj[u].append((v, w)); adj[v].append((u, w))
    
    key_nodes = random.sample(range(2, n), k)
    node_to_bit = {node: i for i, node in enumerate(key_nodes)}
    deps = []
    for _ in range(t):
        u, v = random.sample(key_nodes, 2)
        deps.append((u, v))
    
    # Dijkstra
    dist = {} # (node, mask)
    pq = [(0, 1, 0)] # (cost, node, mask)
    dist[(1, 0)] = 0
    
    final_res = "impossible"
    while pq:
        d, u, mask = heapq.heappop(pq)
        if d > dist.get((u, mask), float('inf')): continue
        if u == n:
            final_res = str(d)
            break
        
        # Update mask if u is a key node
        new_mask = mask
        if u in node_to_bit:
            new_mask |= (1 << node_to_bit[u])
        
        for v, w in adj[u]:
            # Check dependencies for v
            can_visit = True
            if v in node_to_bit:
                for x, y in deps:
                    if y == v and not (new_mask & (1 << node_to_bit[x])):
                        can_visit = False; break
            if can_visit:
                if d + w < dist.get((v, new_mask), float('inf')):
                    dist[(v, new_mask)] = d + w
                    heapq.heappush(pq, (d + w, v, new_mask))
    
    return n, m, k, t, adj, key_nodes, deps, final_res

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        T = 1; in_d, out_d = f"{T}\n", ""
        for _ in range(T):
            n, m, k, t, adj, kn, deps, res = solve()
            in_d += f"{n} {m} {k} {t}\n"
            for u in range(1, n+1):
                for v, w in adj[u]:
                    if u < v: in_d += f"{u} {v} {w}\n"
            in_d += " ".join(map(str, kn)) + "\n"
            for x, y in deps: in_d += f"{x} {y}\n"
            out_d += res + "\n"
        zf.writestr(f"{i}.in", in_d); zf.writestr(f"{i}.out", out_d)
print(f"✅ 成功生成严谨数据包至: {zip_path}")
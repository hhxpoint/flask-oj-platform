import zipfile, random, os
from collections import deque

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

def solve():
    n = random.randint(5, 50)
    a = [random.randint(0, 1) for _ in range(n)]
    adj = [[] for _ in range(n)]
    for i in range(1, n):
        p = random.randint(0, i-1)
        adj[p].append(i); adj[i].append(p)
    
    final_ans = []
    for root in range(n):
        dist = [-1] * n
        dist[root] = 0
        q = deque([root])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
        
        distinct_dists = set()
        for i in range(n):
            if a[i] == 1: distinct_dists.add(dist[i])
        final_ans.append(len(distinct_dists))
    
    return n, a, adj, final_ans

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        n, a, adj, ans = solve()
        in_d = f"{n}\n" + " ".join(map(str, a)) + "\n"
        for u in range(n):
            for v in adj[u]:
                if u < v: in_d += f"{u+1} {v+1}\n"
        out_d = "\n".join(map(str, ans)) + "\n"
        zf.writestr(f"{i}.in", in_d); zf.writestr(f"{i}.out", out_d)
print(f"✅ 成功生成严谨数据包至: {zip_path}")
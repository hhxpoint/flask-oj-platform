import zipfile, random, heapq, os
current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

def solve(n, m, a, b, c):
    pq = [(a[0]*b[0]*c[0], 0, 0, 0)]
    visited = {(0,0,0)}
    res = []
    while pq and len(res) < m:
        val, i, j, k = heapq.heappop(pq)
        res.append(val)
        for ni, nj, nk in [(i+1,j,k), (i,j+1,k), (i,j,k+1)]:
            if ni < n and nj < n and nk < n and (ni,nj,nk) not in visited:
                visited.add((ni,nj,nk))
                heapq.heappush(pq, (a[ni]*b[nj]*c[nk], ni, nj, nk))
    return res

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        T = 1; in_d, out_d = f"{T}\n", ""
        for _ in range(T):
            n, m = (2, 3) if i==1 else (random.randint(10, 50), 10)
            a = sorted([random.randint(1, 100) for _ in range(n)]) if i>1 else [1, 1]
            b = sorted([random.randint(1, 100) for _ in range(n)]) if i>1 else [2, 2]
            c = sorted([random.randint(1, 100) for _ in range(n)]) if i>1 else [1, 1]
            in_d += f"{n} {m}\n" + " ".join(map(str, a)) + "\n" + " ".join(map(str, b)) + "\n" + " ".join(map(str, c)) + "\n"
            out_d += " ".join(map(str, solve(n, m, a, b, c))) + "\n"
        zf.writestr(f"{i}.in", in_d); zf.writestr(f"{i}.out", out_d)
print(f"✅ 成功生成数据包至: {zip_path}")
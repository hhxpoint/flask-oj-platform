import zipfile, random, os
current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

def solve(n, k, a):
    s = sorted(list(set(a)))
    return s[k-1] if k <= len(s) else -1

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        n = random.randint(10, 1000); k = random.randint(1, n)
        a = [random.randint(1, 10**9) for _ in range(n)]
        if i==1: n, k, a = 3, 2, [1, 1, 3]
        zf.writestr(f"{i}.in", f"{n} {k}\n" + " ".join(map(str, a)) + "\n")
        zf.writestr(f"{i}.out", f"{solve(n, k, a)}\n")
print(f"✅ 成功生成数据包至: {zip_path}")
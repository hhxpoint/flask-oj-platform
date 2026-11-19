import zipfile, random, os
current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

def solve(n, m, a):
    low, high, ans = 1, max(a) if a else 1, max(a) if a else 1
    while low <= high:
        mid = (low + high) // 2
        if mid == 0: low = 1; continue
        if sum(x // mid for x in a) <= m: ans, high = mid, mid - 1
        else: low = mid + 1
    return ans

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        T = 10; in_d, out_d = f"{T}\n", ""
        for _ in range(T):
            n, m = random.randint(1, 100), random.randint(1, 10**9)
            a = [random.randint(1, 10**9) for _ in range(n)]
            in_d += f"{n} {m}\n" + " ".join(map(str, a)) + "\n"
            out_d += f"{solve(n, m, a)}\n"
        zf.writestr(f"{i}.in", in_d); zf.writestr(f"{i}.out", out_d)
print(f"✅ 成功生成数据包至: {zip_path}")
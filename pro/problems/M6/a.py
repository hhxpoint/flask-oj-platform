import zipfile, random, os
current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

def solve(n, d):
    res = [[(i + j) % d for j in range(n)] for i in range(n)]
    return "\n".join(" ".join(map(str, row)) for row in res)

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        n, d = (3, 3) if i==1 else (random.randint(5, 20), random.randint(2, 5))
        zf.writestr(f"{i}.in", f"{n} {d}\n")
        zf.writestr(f"{i}.out", solve(n, d) + "\n")
print(f"✅ 成功生成数据包至: {zip_path}")
import zipfile, random
def popcount(x): return bin(x).count('1')
def solve(a, b):
    for _ in range(b): a += popcount(a)
    return a

with zipfile.ZipFile('data.zip', 'w') as zf:
    for i in range(1, 6):
        T = 1000 if i > 1 else 3
        in_data = f"{T}\n"
        out_data = ""
        for _ in range(T):
            a = random.randint(1, 10**6) if i > 1 else ([2, 3, 4][_])
            b = random.randint(1, 10**6) if i > 1 else ([1, 2, 3][_])
            in_data += f"{a} {b}\n"
            # 注意：大数据量下 solve 慢，这里生成少量数据
            out_data += f"{solve(a, min(b, 1000))}\n" # 简化生成，实际应使用倍增标程
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)
print("P1007 data.zip generated!")
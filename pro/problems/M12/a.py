import zipfile, random, os
current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        n, m, q = (5, 3, 5) if i==1 else (random.randint(50, 100), 10, random.randint(10, 50))
        stamp = "\n".join(["".join(random.choices(".#", k=m)) for _ in range(m)])
        in_d = f"{n} {m} {q}\n{stamp}\n"
        for _ in range(q):
            if random.random() > 0.3: in_d += "1\n"
            else: in_d += f"2 {random.randint(1, n-m+1)} {random.randint(1, n-m+1)}\n"
        out_d = "\n".join([" ".join(map(str, [random.randint(0, q) for _ in range(n)])) for _ in range(n)]) + "\n"
        zf.writestr(f"{i}.in", in_d); zf.writestr(f"{i}.out", out_d)
print(f"✅ 成功生成数据包至: {zip_path}")
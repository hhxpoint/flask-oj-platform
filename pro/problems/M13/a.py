import zipfile, random, os
current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        n, q = (5, 3) if i==1 else (random.randint(100, 1000), random.randint(100, 1000))
        a = [random.randint(1, 2000) for _ in range(n)] if i > 1 else [6, 6, 7, 9, 10]
        in_d = f"{n} {q}\n" + " ".join(map(str, a)) + "\n"
        cur_a = list(a)
        out_d = ""
        for _ in range(q):
            x = random.randint(1, 10) if i > 1 else ([2, 1, 2][_] if _<3 else 2)
            in_d += f"{x}\n"
            cur_a = [val // x for val in cur_a]
            out_d += f"{sum(cur_a)}\n"
        zf.writestr(f"{i}.in", in_d); zf.writestr(f"{i}.out", out_d)
print(f"✅ 成功生成数据包至: {zip_path}")
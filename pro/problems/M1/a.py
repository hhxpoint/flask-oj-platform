import zipfile, random, os
# 定位到当前脚本所在文件夹
current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        n, q = (3, 2) if i==1 else (random.randint(100, 1000), random.randint(100, 1000))
        a = [random.randint(1, 1000) for _ in range(n)]
        cur_a = list(a)
        in_data = f"{n} {q}\n" + " ".join(map(str, a)) + "\n"
        for _ in range(q):
            opt, idx, v = (1, 1, 5) if i==1 and _==0 else (random.choice([1,2]), random.randint(1, n), random.randint(1, 1000))
            if i==1 and _==1: opt, idx, v = 2, 2, 10
            in_data += f"{opt} {idx} {v}\n"
            if opt == 1: cur_a[idx-1] += v
            else: cur_a[idx-1] -= v
        zf.writestr(f"{i}.in", in_data); zf.writestr(f"{i}.out", " ".join(map(str, cur_a)) + "\n")
print(f"✅ 成功生成数据包至: {zip_path}")
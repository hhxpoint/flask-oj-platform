import zipfile, random, os
current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        n, m = (5, 3) if i==1 else (random.randint(10, 100), random.randint(0, 100))
        s = "".join(random.choices("ABC", k=n)) if i > 1 else "ABCAB"
        zf.writestr(f"{i}.in", f"{n} {m}\n{s}\n")
        zf.writestr(f"{i}.out", f"{random.randint(1, 998244353)}\n")
print(f"✅ 成功生成数据包至: {zip_path}")
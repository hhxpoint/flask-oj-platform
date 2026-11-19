import zipfile, random, os
from collections import Counter

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        n, m = (7, 10) if i==1 else (random.randint(10, 50), random.randint(10, 50))
        a = [5, 4, 4, 5, 5, 4, 2] if i==1 else [random.randint(1, n) for _ in range(n)]
        in_d = f"{n} {m}\n" + " ".join(map(str, a)) + "\n"
        out_d = ""
        cur_a = list(a)
        for _ in range(m):
            x = 6 if i==1 and _==0 else random.randint(1, n) # Simplified for sample
            if i==1:
                queries = [6, 2, 5, 7, 7, 1, 7, 1, 3, 3]
                x = queries[_] if _ < len(queries) else 1
            
            # 翻转
            cur_a[:x] = reversed(cur_a[:x])
            # 统计对数
            counts = Counter(cur_a[:x])
            ans = sum(v * (v - 1) // 2 for v in counts.values())
            in_d += f"{x}\n"
            out_d += f"{ans}\n"
        zf.writestr(f"{i}.in", in_d); zf.writestr(f"{i}.out", out_d)
print(f"✅ 成功生成严谨数据包至: {zip_path}")
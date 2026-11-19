import zipfile, random, math, os
current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

def check(t, x):
    if x == 0: return "Yes"
    if t < 1.0: return "Yes" if x <= 1 else "No"
    if t == 1.0: return "Yes"
    curr_x = x
    if t > 1:
        max_i = int(math.log(x + 1, t)) if x > 0 else 0
        for i in range(max_i, -1, -1):
            val = int(t**i)
            if curr_x >= val: curr_x -= val
        return "Yes" if curr_x == 0 else "No"
    return "No"

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        T = 1000 if i > 1 else 5
        in_d, out_d = f"{T}\n", ""
        for _ in range(T):
            t = round(random.uniform(0, 5), 4) if i > 1 else ([2.0, 3.2, 0.0, 0.5, 0.9999][_] if i==1 and _<5 else 2.0)
            x = random.randint(0, 10**6) if i > 1 else ([3, 4, 0, 1, 10**9][_] if i==1 and _<5 else 1)
            in_d += f"{t:.4f} {x}\n"
            out_d += f"{check(t, x)}\n"
        zf.writestr(f"{i}.in", in_d); zf.writestr(f"{i}.out", out_d)
print(f"✅ 成功生成数据包至: {zip_path}")
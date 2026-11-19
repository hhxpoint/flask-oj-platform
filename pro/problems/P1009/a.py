import zipfile, random, math
with zipfile.ZipFile('data.zip', 'w') as zf:
    for i in range(1, 6):
        T = 25 if i > 1 else 3
        in_data = f"{T}\n"
        out_data = ""
        for _ in range(T):
            a = random.randint(1, 5) if i > 1 else ([3, 2, 2][_])
            b = random.randint(1, 5) if i > 1 else ([3, 4, 5][_])
            in_data += f"{a} {b}\n"
            out_data += f"{math.lcm(a, b)}\n"
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)
print("P1008 data.zip generated!")
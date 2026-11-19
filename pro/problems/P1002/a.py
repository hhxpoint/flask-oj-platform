import zipfile, random
with zipfile.ZipFile('data.zip', 'w') as zf:
    for i in range(1, 6):
        T = 1000 if i > 1 else 4
        in_data = f"{T}\n"
        out_data = ""
        for _ in range(T):
            k = random.randint(1, 10**9)
            n = random.randint(1, k)
            in_data += f"{n} {k}\n"
            out_data += "Alice\n"
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)
print("P1002 data.zip generated!")
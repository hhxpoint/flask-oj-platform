import zipfile, random, string
with zipfile.ZipFile('data.zip', 'w') as zf:
    for i in range(1, 6):
        T = 10 if i > 1 else 2
        in_data = f"{T}\n"
        out_data = ""
        for _ in range(T):
            n = random.randint(1, 100) if i > 1 else 5
            in_data += f"{n}\n"
            s = ''.join(random.choices(string.ascii_lowercase, k=n)) if i > 1 else (["abbca", "aaaab"][_])
            in_data += s + "\n"
            costs = [str(random.randint(1, 100)) for _ in range(n)] if i > 1 else (["1 1 1 1 1", "1 1 1 1 5"][_]).split()
            in_data += " ".join(costs) + "\n"
            out_data += "0\n" # 占位
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)
print("P1005 data.zip generated!")
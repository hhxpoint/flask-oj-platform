import zipfile, random
with zipfile.ZipFile('data.zip', 'w') as zf:
    for i in range(1, 6):
        T = 10 if i > 1 else 3
        in_data = f"{T}\n"
        out_data = ""
        for _ in range(T):
            n = random.randint(1, 100) if i > 1 else ([2, 2, 2][_])
            m = random.randint(1, 1000) if i > 1 else ([2, 2, 1][_])
            in_data += f"{n} {m}\n"
            nums = [str(random.randint(1, 10**9)) for _ in range(n)] if i > 1 else (["9 103", "2000 296", "99999 99999"][_]).split()
            in_data += " ".join(nums) + "\n"
            out_data += "0\n" # 占位，实际需运行标程生成
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)
print("P1004 data.zip generated!")
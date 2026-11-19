import zipfile, random, math
def get_area(n):
    return n / (4 * math.tan(math.pi / n))

with zipfile.ZipFile('data.zip', 'w') as zf:
    for i in range(1, 6):
        T = 50 if i > 1 else 2
        in_data = f"{T}\n"
        out_data = ""
        for _ in range(T):
            n = random.randint(3, 100) if i > 1 else (4 if _ == 0 else 5)
            in_data += f"{n}\n"
            out_data += f"{get_area(n):.2f}\n"
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)
print("P1002 data.zip generated!")
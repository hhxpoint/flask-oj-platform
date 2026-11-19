import zipfile, random

def solve(n):
    # MST weight sum for XOR complete graph from 0 to n-1 is sum of lowbit(i) for i=1 to n-1
    # Formula: Sum_{i=1 to N} lowbit(i) = Sum_{k=0} 2^k * floor((N + 2^k) / 2^(k+1))
    N = n - 1
    ans = 0
    k = 0
    while (1 << k) <= N:
        ans += (1 << k) * ((N + (1 << k)) // (1 << (k + 1)))
        k += 1
    return ans

with zipfile.ZipFile('data.zip', 'w') as zf:
    for i in range(1, 6):
        T = 1000 if i > 1 else 3
        in_data = f"{T}\n"
        out_data = ""
        for _ in range(T):
            n = random.randint(2, 10**9) if i > 1 else ([2,3,4][_])
            in_data += f"{n}\n"
            out_data += f"{solve(n)}\n"
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)
print("P1003 data.zip generated!")
import zipfile, random, string, os

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

def solve():
    n = random.randint(10, 100)
    s_list = [''.join(random.choices(string.ascii_lowercase, k=random.randint(1, 20))) for _ in range(n)]
    
    trie = {}
    for s in s_list:
        curr = trie
        for char in s:
            curr = curr.setdefault('__children__', {}).setdefault(char, {'__cnt__': 0})
            curr['__cnt__'] = curr.get('__cnt__', 0) + 1
            
    total_lcp = 0
    stack = [trie]
    while stack:
        curr = stack.pop()
        if '__children__' in curr:
            for char, node in curr['__children__'].items():
                cnt = node.get('__cnt__', 0)
                total_lcp += cnt * (cnt - 1) // 2
                stack.append(node)
    
    # 题目要求的是两两之和，且包含(i,j)和(j,i)以及i=j，
    # 我们的 LCP(i,j) = LCP(j,i), LCP(i,i) = len(s_i)
    # 最终结果 = 2 * sum_{i<j} LCP(i,j) + sum len(s_i)
    # 上面计算的是 sum_{i<j} LCP(i,j)，所以：
    final_ans = 2 * total_lcp + sum(len(s) for s in s_list)
    return n, s_list, final_ans % 998244353

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        n, s, ans = solve()
        in_d = f"{n}\n" + "\n".join(s) + "\n"
        zf.writestr(f"{i}.in", in_d); zf.writestr(f"{i}.out", f"{ans}\n")
print(f"✅ 成功生成严谨数据包至: {zip_path}")
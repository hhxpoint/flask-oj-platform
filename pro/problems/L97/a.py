import zipfile, random, os

def solve(s1, s2, s3):
    """交错字符串 - 动态规划"""
    if len(s1) + len(s2) != len(s3):
        return False
    
    m, n = len(s1), len(s2)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    
    # 初始化第一行
    for j in range(1, n + 1):
        dp[0][j] = dp[0][j-1] and s2[j-1] == s3[j-1]
    
    # 初始化第一列
    for i in range(1, m + 1):
        dp[i][0] = dp[i-1][0] and s1[i-1] == s3[i-1]
    
    # 填充DP表
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = (dp[i-1][j] and s1[i-1] == s3[i+j-1]) or \
                      (dp[i][j-1] and s2[j-1] == s3[i+j-1])
    
    return dp[m][n]

def generate_interleaving_strings():
    """生成交错字符串"""
    # 生成两个随机字符串
    len1 = random.randint(1, 8)
    len2 = random.randint(1, 8)
    
    s1 = ''.join(random.choices('abc', k=len1))
    s2 = ''.join(random.choices('def', k=len2))
    
    # 生成交错字符串
    s3 = ""
    i, j = 0, 0
    while i < len1 or j < len2:
        if i < len1 and j < len2:
            if random.random() < 0.5:
                s3 += s1[i]
                i += 1
            else:
                s3 += s2[j]
                j += 1
        elif i < len1:
            s3 += s1[i]
            i += 1
        else:
            s3 += s2[j]
            j += 1
    
    return s1, s2, s3

def generate_non_interleaving_strings():
    """生成非交错字符串"""
    s1 = ''.join(random.choices('abc', k=random.randint(1, 6)))
    s2 = ''.join(random.choices('def', k=random.randint(1, 6)))
    s3 = ''.join(random.choices('xyz', k=len(s1) + len(s2)))
    return s1, s2, s3

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            s1, s2, s3 = "aabcc", "dbbca", "aadbbcbcac"
        elif i == 2:
            # 样例2
            s1, s2, s3 = "aabcc", "dbbca", "aadbbbaccc"
        elif i == 3:
            # 样例3
            s1, s2, s3 = "", "a", ""
        else:
            # 随机生成
            if random.random() < 0.6:  # 60%交错
                s1, s2, s3 = generate_interleaving_strings()
            else:
                s1, s2, s3 = generate_non_interleaving_strings()
        
        result = solve(s1, s2, s3)
        
        in_data = f"{s1}\n{s2}\n{s3}\n"
        out_data = "true\n" if result else "false\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
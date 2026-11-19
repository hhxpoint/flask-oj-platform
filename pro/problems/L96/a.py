import zipfile, random, os

def solve(n):
    """不同的二叉搜索树 - 动态规划（卡特兰数）"""
    if n <= 1:
        return 1
    
    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1
    
    for i in range(2, n + 1):
        for j in range(1, i + 1):
            dp[i] += dp[j - 1] * dp[i - j]
    
    return dp[n]

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            n = 3
        elif i == 2:
            # 样例2
            n = 1
        elif i == 3:
            # 样例3
            n = 4
        else:
            # 随机生成
            n = random.randint(1, 15)
        
        result = solve(n)
        
        in_data = f"{n}\n"
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
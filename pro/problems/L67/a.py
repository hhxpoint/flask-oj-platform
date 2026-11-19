import zipfile, random, os

def solve(word1, word2):
    """编辑距离 - 动态规划"""
    m, n = len(word1), len(word2)
    
    # dp[i][j] 表示 word1[:i] 转换为 word2[:j] 的最少操作数
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # 初始化边界条件
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    # 填充dp表
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = min(
                    dp[i-1][j] + 1,      # 删除
                    dp[i][j-1] + 1,      # 插入
                    dp[i-1][j-1] + 1     # 替换
                )
    
    return dp[m][n]

def generate_random_word(max_length=20):
    """生成随机单词"""
    length = random.randint(0, max_length)
    return ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(length))

def generate_related_words(max_length=20):
    """生成相关的单词对（通过编辑操作）"""
    base_word = generate_random_word(max_length // 2)
    word1 = base_word
    
    # 对base_word进行随机编辑操作生成word2
    word2 = list(base_word)
    num_operations = random.randint(1, 5)
    
    for _ in range(num_operations):
        op = random.randint(0, 2)
        if op == 0 and len(word2) > 0:  # 删除
            idx = random.randint(0, len(word2) - 1)
            word2.pop(idx)
        elif op == 1:  # 插入
            idx = random.randint(0, len(word2))
            char = random.choice('abcdefghijklmnopqrstuvwxyz')
            word2.insert(idx, char)
        elif op == 2 and len(word2) > 0:  # 替换
            idx = random.randint(0, len(word2) - 1)
            char = random.choice('abcdefghijklmnopqrstuvwxyz')
            word2[idx] = char
    
    word2 = ''.join(word2)
    return word1, word2

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            word1, word2 = "horse", "ros"
        elif i == 2:
            # 样例2
            word1, word2 = "intention", "execution"
        elif i == 3:
            # 样例3
            word1, word2 = "a", "a"
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%相关
                word1, word2 = generate_related_words(30)
            else:
                word1 = generate_random_word(30)
                word2 = generate_random_word(30)
        
        result = solve(word1, word2)
        
        in_data = f"{word1}\n{word2}\n"
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
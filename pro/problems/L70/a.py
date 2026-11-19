import zipfile, random, os

def solve(text1, text2):
    """最长公共子序列 - 动态规划"""
    m, n = len(text1), len(text2)
    
    # dp[i][j] 表示 text1[:i] 和 text2[:j] 的LCS长度
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    return dp[m][n]

def generate_common_subsequence(max_length=50):
    """生成有公共子序列的字符串对"""
    # 先生成公共子序列
    common_len = random.randint(1, max_length // 2)
    common_seq = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(common_len))
    
    # 在common_seq中插入随机字符生成text1和text2
    def insert_random_chars(base, max_insert=20):
        result = list(base)
        num_inserts = random.randint(0, max_insert)
        for _ in range(num_inserts):
            pos = random.randint(0, len(result))
            char = random.choice('abcdefghijklmnopqrstuvwxyz')
            result.insert(pos, char)
        return ''.join(result)
    
    text1 = insert_random_chars(common_seq, 30)
    text2 = insert_random_chars(common_seq, 30)
    
    return text1, text2

def generate_random_strings(max_length=50):
    """生成随机字符串对"""
    text1 = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(random.randint(1, max_length)))
    text2 = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(random.randint(1, max_length)))
    return text1, text2

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            text1, text2 = "abcde", "ace"
        elif i == 2:
            # 样例2
            text1, text2 = "abc", "abc"
        elif i == 3:
            # 样例3
            text1, text2 = "abc", "def"
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%有公共子序列
                text1, text2 = generate_common_subsequence(100)
            else:
                text1, text2 = generate_random_strings(100)
        
        result = solve(text1, text2)
        
        in_data = f"{text1}\n{text2}\n"
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
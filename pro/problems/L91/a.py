import zipfile, random, os

def solve(s):
    """解码方法 - 动态规划"""
    if not s or s[0] == '0':
        return 0
    
    n = len(s)
    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1
    
    for i in range(2, n + 1):
        # 单个字符解码
        if s[i-1] != '0':
            dp[i] += dp[i-1]
        
        # 两个字符解码
        two_digit = int(s[i-2:i])
        if 10 <= two_digit <= 26:
            dp[i] += dp[i-2]
    
    return dp[n]

def generate_valid_string(max_len=20):
    """生成有效的编码字符串"""
    length = random.randint(1, max_len)
    s = ""
    
    i = 0
    while i < length:
        if i == length - 1:
            # 最后一个字符不能是0
            s += str(random.randint(1, 9))
            i += 1
        else:
            choice = random.random()
            if choice < 0.3:  # 30%概率生成10-26
                num = random.randint(10, 26)
                s += str(num)
                i += 2
            elif choice < 0.6:  # 30%概率生成1-9
                s += str(random.randint(1, 9))
                i += 1
            else:  # 40%概率生成其他有效组合
                first = random.randint(1, 2)
                if first == 1:
                    second = random.randint(0, 9)
                else:
                    second = random.randint(0, 6)
                s += str(first) + str(second)
                i += 2
    
    return s[:length]

def generate_invalid_string(max_len=20):
    """生成无效的编码字符串（包含0开头）"""
    length = random.randint(2, max_len)
    s = ""
    
    # 确保包含无效的0开头
    pos = random.randint(0, length - 2)
    
    for i in range(length):
        if i == pos:
            s += "0"
            # 下一个字符可以是任意数字
            if i + 1 < length:
                s += str(random.randint(0, 9))
                i += 1
        elif i < len(s):
            continue
        else:
            s += str(random.randint(1, 9))
    
    return s[:length]

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            s = "12"
        elif i == 2:
            # 样例2
            s = "226"
        elif i == 3:
            # 样例3
            s = "06"
        else:
            # 随机生成
            if random.random() < 0.7:  # 70%有效
                s = generate_valid_string(15)
            else:
                s = generate_invalid_string(15)
        
        result = solve(s)
        
        in_data = s + "\n"
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
import zipfile, random, os

def solve(s):
    """最长有效括号 - 动态规划"""
    if not s:
        return 0
    
    n = len(s)
    dp = [0] * n
    max_len = 0
    
    for i in range(1, n):
        if s[i] == ')':
            if s[i-1] == '(':
                # ...()
                dp[i] = (dp[i-2] if i >= 2 else 0) + 2
            elif dp[i-1] > 0:
                # ...))
                j = i - dp[i-1] - 1
                if j >= 0 and s[j] == '(':
                    dp[i] = dp[i-1] + 2 + (dp[j-1] if j >= 1 else 0)
            
            max_len = max(max_len, dp[i])
    
    return max_len

def generate_valid_parentheses(max_len=50):
    """生成有效的括号字符串"""
    length = random.randint(0, max_len // 2) * 2
    if length == 0:
        return ""
    
    # 使用栈方法生成有效括号
    result = []
    open_count = 0
    total_pairs = length // 2
    
    for _ in range(length):
        if open_count < total_pairs and (open_count == 0 or random.random() < 0.7):
            result.append('(')
            open_count += 1
        else:
            result.append(')')
            open_count -= 1
    
    return ''.join(result)

def generate_random_parentheses(max_len=50):
    """生成随机括号字符串"""
    length = random.randint(0, max_len)
    if length == 0:
        return ""
    
    return ''.join(random.choice('()') for _ in range(length))

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            s = "(()"
        elif i == 2:
            # 样例2
            s = ")()())"
        elif i == 3:
            # 样例3
            s = ""
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%有效
                s = generate_valid_parentheses(100)
            else:
                s = generate_random_parentheses(100)
        
        result = solve(s)
        
        in_data = f"{s}\n"
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
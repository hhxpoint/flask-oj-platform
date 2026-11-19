import zipfile, random, os

def solve(s):
    """最长回文子串 - 中心扩展法"""
    if not s:
        return ""
    
    start = 0
    max_len = 1
    
    def expand_around_center(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return right - left - 1
    
    for i in range(len(s)):
        # 奇数长度回文
        len1 = expand_around_center(i, i)
        # 偶数长度回文
        len2 = expand_around_center(i, i + 1)
        
        current_max = max(len1, len2)
        if current_max > max_len:
            max_len = current_max
            start = i - (current_max - 1) // 2
    
    return s[start:start + max_len]

def generate_palindrome(max_length=50):
    """生成回文字符串"""
    length = random.randint(1, max_length)
    half_length = (length + 1) // 2
    first_half = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz0123456789') for _ in range(half_length))
    
    if length % 2 == 0:
        palindrome = first_half + first_half[::-1]
    else:
        palindrome = first_half + first_half[-2::-1]
    
    return palindrome

def generate_random_string_with_palindrome(max_length=50):
    """生成包含回文的随机字符串"""
    # 先生成一个回文
    palindrome = generate_palindrome(min(20, max_length // 2))
    # 在前后添加随机字符
    prefix_len = random.randint(0, max_length // 3)
    suffix_len = random.randint(0, max_length // 3)
    
    prefix = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz0123456789') for _ in range(prefix_len))
    suffix = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz0123456789') for _ in range(suffix_len))
    
    result = prefix + palindrome + suffix
    if len(result) > max_length:
        result = result[:max_length]
    
    return result

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            s = "babad"
        elif i == 2:
            # 样例2
            s = "cbbd"
        elif i == 3:
            # 样例3
            s = "a"
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%纯回文
                s = generate_palindrome(100)
            else:
                s = generate_random_string_with_palindrome(100)
        
        result = solve(s)
        
        in_data = f"{s}\n"
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
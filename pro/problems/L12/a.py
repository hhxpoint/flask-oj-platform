import zipfile, random, os
from collections import Counter

def solve(s, t):
    """最小覆盖子串 - 滑动窗口"""
    if not s or not t or len(t) > len(s):
        return ""
    
    t_count = Counter(t)
    required = len(t_count)
    formed = 0
    window_count = {}
    
    left = right = 0
    min_len = float('inf')
    min_left = 0
    
    while right < len(s):
        # 扩展窗口
        char = s[right]
        window_count[char] = window_count.get(char, 0) + 1
        
        if char in t_count and window_count[char] == t_count[char]:
            formed += 1
        
        # 收缩窗口
        while left <= right and formed == required:
            char = s[left]
            
            if right - left + 1 < min_len:
                min_len = right - left + 1
                min_left = left
            
            window_count[char] -= 1
            if char in t_count and window_count[char] < t_count[char]:
                formed -= 1
            
            left += 1
        
        right += 1
    
    return "" if min_len == float('inf') else s[min_left:min_left + min_len]

def generate_valid_case():
    """生成有效的测试用例"""
    # 生成t
    t_length = random.randint(1, 5)
    t_chars = random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz', k=t_length)
    t = ''.join(t_chars)
    
    # 确保s包含t的所有字符
    s_chars = list(t)
    # 添加额外字符
    extra_length = random.randint(0, 20)
    for _ in range(extra_length):
        s_chars.append(random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'))
    
    random.shuffle(s_chars)
    s = ''.join(s_chars)
    
    return s, t

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            s, t = "ADOBECODEBANC", "ABC"
        elif i == 2:
            # 样例2
            s, t = "a", "a"
        elif i == 3:
            # 样例3
            s, t = "a", "aa"
        else:
            # 随机生成
            if random.random() < 0.5:
                s, t = generate_valid_case()
            else:
                # 无效情况
                s = ''.join(random.choices('xyz', k=random.randint(1, 10)))
                t = ''.join(random.choices('abc', k=random.randint(1, 5)))
        
        in_data = f"{s}\n{t}\n"
        result = solve(s, t)
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
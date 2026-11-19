import zipfile, random, os

def solve(s):
    """回文子串 - 中心扩展法"""
    if not s:
        return 0
    
    count = 0
    
    def expand_around_center(left, right):
        nonlocal count
        while left >= 0 and right < len(s) and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1
    
    for i in range(len(s)):
        # 奇数长度回文
        expand_around_center(i, i)
        # 偶数长度回文
        expand_around_center(i, i + 1)
    
    return count

def generate_random_string(max_length=50):
    """生成随机字符串"""
    length = random.randint(1, max_length)
    return ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(length))

def generate_repetitive_string(max_length=50):
    """生成重复字符的字符串（会产生很多回文）"""
    length = random.randint(1, max_length)
    char = random.choice('abcdefghijklmnopqrstuvwxyz')
    return char * length

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            s = "abc"
        elif i == 2:
            # 样例2
            s = "aaa"
        elif i == 3:
            # 样例3
            s = "a"
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%重复字符
                s = generate_repetitive_string(100)
            else:
                s = generate_random_string(100)
        
        result = solve(s)
        
        in_data = f"{s}\n"
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
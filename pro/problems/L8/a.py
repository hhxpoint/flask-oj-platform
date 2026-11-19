import zipfile, random, os
import string

def solve(s):
    """无重复字符的最长子串 - 滑动窗口"""
    if not s:
        return 0
    
    char_set = set()
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)
    
    return max_length

def generate_random_string(length, charset=None):
    """生成随机字符串"""
    if charset is None:
        charset = string.ascii_letters + string.digits + "!@#$%^&*()_+-=[]{}|;:,.<>? "
    return ''.join(random.choices(charset, k=length))

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            s = "abcabcbb"
        elif i == 2:
            # 样例2
            s = "bbbbb"
        elif i == 3:
            # 样例3
            s = "pwwkew"
        elif i == 4:
            # 空字符串
            s = ""
        else:
            # 随机生成
            length = random.randint(0, 1000)
            if length == 0:
                s = ""
            else:
                # 有一定概率生成包含重复字符的字符串
                if random.random() < 0.5:
                    # 生成有重复的
                    base_chars = random.choices(string.ascii_lowercase, k=min(10, length))
                    s = ''.join(random.choices(base_chars, k=length))
                else:
                    # 生成无重复的（但长度有限制）
                    unique_chars = list(string.ascii_letters + string.digits)
                    random.shuffle(unique_chars)
                    s = ''.join(unique_chars[:min(length, len(unique_chars))])
        
        in_data = s + "\n"
        out_data = f"{solve(s)}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
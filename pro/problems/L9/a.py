import zipfile, random, os
import string

def solve(s, p):
    """找到字符串中所有字母异位词"""
    if len(p) > len(s):
        return []
    
    result = []
    s_count = [0] * 26
    p_count = [0] * 26
    
    # 初始化窗口和p的字符计数
    for i in range(len(p)):
        s_count[ord(s[i]) - ord('a')] += 1
        p_count[ord(p[i]) - ord('a')] += 1
    
    if s_count == p_count:
        result.append(0)
    
    # 滑动窗口
    for i in range(len(p), len(s)):
        # 添加新字符
        s_count[ord(s[i]) - ord('a')] += 1
        # 移除旧字符
        s_count[ord(s[i - len(p)]) - ord('a')] -= 1
        
        if s_count == p_count:
            result.append(i - len(p) + 1)
    
    return result

def generate_anagram(base):
    """生成base的字母异位词"""
    chars = list(base)
    random.shuffle(chars)
    return ''.join(chars)

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            s, p = "cbaebabacd", "abc"
        elif i == 2:
            # 样例2
            s, p = "abab", "ab"
        elif i == 3:
            # 样例3
            s, p = "abcdefg", "xyz"
        else:
            # 随机生成
            p_len = random.randint(1, 10)
            p = ''.join(random.choices(string.ascii_lowercase, k=p_len))
            
            s_len = random.randint(p_len, p_len + 50)
            s_chars = []
            
            # 确保有一定概率包含异位词
            if random.random() < 0.5:
                # 在s中插入p的异位词
                s_parts = []
                remaining_len = s_len
                
                while remaining_len > 0:
                    if remaining_len >= p_len and random.random() < 0.3:
                        # 插入一个异位词
                        s_parts.append(generate_anagram(p))
                        remaining_len -= p_len
                    else:
                        # 插入随机字符
                        take = min(remaining_len, random.randint(1, 5))
                        s_parts.append(''.join(random.choices(string.ascii_lowercase, k=take)))
                        remaining_len -= take
                
                s = ''.join(s_parts)[:s_len]
            else:
                # 完全随机
                s = ''.join(random.choices(string.ascii_lowercase, k=s_len))
        
        in_data = f"{s}\n{p}\n"
        indices = solve(s, p)
        if indices:
            out_data = f"{len(indices)}\n" + " ".join(map(str, sorted(indices))) + "\n"
        else:
            out_data = "0\n\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
import zipfile, random, os
from collections import defaultdict

def solve(strs):
    """字母异位词分组"""
    groups = defaultdict(list)
    for s in strs:
        key = ''.join(sorted(s))
        groups[key].append(s)
    return list(groups.values())

def generate_random_string(length):
    """生成随机字符串"""
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=length))

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
        elif i == 2:
            # 样例2
            strs = ["abc", "bca", "cab"]
        else:
            # 随机生成
            n = random.randint(3, 20)
            strs = []
            # 创建一些字母异位词组
            base_words = []
            for _ in range(random.randint(2, 5)):
                length = random.randint(2, 6)
                base_word = generate_random_string(length)
                base_words.append(base_word)
            
            for _ in range(n):
                if base_words and random.random() < 0.7:
                    # 从已有base word中选择并打乱
                    base = random.choice(base_words)
                    anagram = ''.join(random.sample(base, len(base)))
                    strs.append(anagram)
                else:
                    # 完全随机的单词
                    length = random.randint(2, 6)
                    strs.append(generate_random_string(length))
        
        in_data = f"{len(strs)}\n" + "\n".join(strs) + "\n"
        groups = solve(strs)
        out_data = ""
        for group in groups:
            out_data += " ".join(group) + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
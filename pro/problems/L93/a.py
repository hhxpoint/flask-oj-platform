import zipfile, random, os

def solve(s):
    """复原 IP 地址 - 回溯法"""
    def is_valid(segment):
        # 检查段是否有效
        if len(segment) > 1 and segment[0] == '0':
            return False
        if int(segment) > 255:
            return False
        return True
    
    def backtrack(start, path):
        if len(path) == 4:
            if start == len(s):
                result.append(".".join(path))
            return
        
        for i in range(1, 4):  # 每段最多3位
            if start + i > len(s):
                break
            segment = s[start:start+i]
            if is_valid(segment):
                path.append(segment)
                backtrack(start + i, path)
                path.pop()
    
    result = []
    backtrack(0, [])
    return sorted(result)

def generate_valid_ip_string():
    """生成有效的IP字符串"""
    # 生成4个有效的IP段
    segments = []
    for _ in range(4):
        if random.random() < 0.3:  # 30%概率是0
            segments.append("0")
        else:
            num = random.randint(1, 255)
            segments.append(str(num))
    
    return "".join(segments)

def generate_invalid_ip_string():
    """生成可能无效的IP字符串"""
    length = random.randint(4, 12)
    s = ""
    for _ in range(length):
        s += str(random.randint(0, 9))
    return s

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            s = "25525511135"
        elif i == 2:
            # 样例2
            s = "0000"
        elif i == 3:
            # 样例3
            s = "101023"
        else:
            # 随机生成
            if random.random() < 0.6:  # 60%有效IP字符串
                s = generate_valid_ip_string()
            else:
                s = generate_invalid_ip_string()
        
        result = solve(s)
        
        in_data = s + "\n"
        out_data = ""
        for ip in result:
            out_data += ip + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
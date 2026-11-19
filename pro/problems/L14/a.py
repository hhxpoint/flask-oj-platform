import zipfile, random, os

def solve(intervals):
    """合并区间"""
    if not intervals:
        return []
    
    # 按起始位置排序
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    
    for current in intervals[1:]:
        last = merged[-1]
        if current[0] <= last[1]:  # 重叠
            merged[-1] = [last[0], max(last[1], current[1])]
        else:
            merged.append(current)
    
    return merged

def generate_intervals(n):
    """生成随机区间"""
    intervals = []
    for _ in range(n):
        start = random.randint(0, 1000)
        end = random.randint(start, start + random.randint(0, 100))
        intervals.append([start, end])
    return intervals

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
        elif i == 2:
            # 样例2
            intervals = [[1, 4], [4, 5]]
        elif i == 3:
            # 样例3
            intervals = [[1, 2], [3, 4], [5, 6]]
        else:
            # 随机生成
            n = random.randint(1, 100)
            intervals = generate_intervals(n)
        
        in_data = f"{len(intervals)}\n"
        for start, end in intervals:
            in_data += f"{start} {end}\n"
        
        merged = solve(intervals)
        out_data = f"{len(merged)}\n"
        for start, end in merged:
            out_data += f"{start} {end}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
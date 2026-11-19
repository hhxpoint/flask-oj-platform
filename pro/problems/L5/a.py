import zipfile, random, os

def solve(height):
    """盛最多水的容器 - 双指针解法"""
    left, right = 0, len(height) - 1
    max_area = 0
    
    while left < right:
        width = right - left
        current_height = min(height[left], height[right])
        area = width * current_height
        max_area = max(max_area, area)
        
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    
    return max_area

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        elif i == 2:
            # 样例2
            height = [1, 1]
        elif i == 3:
            # 样例3
            height = [1, 2, 1, 1]
        else:
            # 随机生成
            n = random.randint(2, 1000)
            height = [random.randint(0, 10000) for _ in range(n)]
        
        in_data = f"{len(height)}\n" + " ".join(map(str, height)) + "\n"
        out_data = f"{solve(height)}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
import zipfile, random, os

def solve(height):
    """接雨水 - 双指针解法"""
    if not height:
        return 0
    
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    
    while left < right:
        if height[left] < height[right]:
            if height[left] >= left_max:
                left_max = height[left]
            else:
                water += left_max - height[left]
            left += 1
        else:
            if height[right] >= right_max:
                right_max = height[right]
            else:
                water += right_max - height[right]
            right -= 1
    
    return water

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
        elif i == 2:
            # 样例2
            height = [4, 2, 0, 3, 2, 5]
        elif i == 3:
            # 样例3
            height = [1, 0, 1]
        else:
            # 随机生成
            n = random.randint(1, 1000)
            height = [random.randint(0, 1000) for _ in range(n)]
        
        in_data = f"{len(height)}\n" + " ".join(map(str, height)) + "\n"
        out_data = f"{solve(height)}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
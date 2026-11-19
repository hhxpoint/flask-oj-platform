import zipfile, random, os

def solve(nums):
    """跳跃游戏 II - 贪心"""
    if len(nums) <= 1:
        return 0
    
    jumps = 0
    current_end = 0
    farthest = 0
    
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            jumps += 1
            current_end = farthest
            if current_end >= len(nums) - 1:
                break
    
    return jumps

def generate_random_array(max_n=50):
    """生成随机数组（保证可达）"""
    n = random.randint(1, max_n)
    if n == 1:
        return [0]
    
    nums = [0] * n
    # 确保第一个元素足够大
    nums[0] = random.randint(1, n - 1)
    
    # 随机填充其他元素，确保可达
    for i in range(1, n - 1):
        nums[i] = random.randint(0, n - i - 1)
    
    # 最后一个元素可以是任意值
    nums[n-1] = random.randint(0, 10)
    
    return nums

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [2, 3, 1, 1, 4]
        elif i == 2:
            # 样例2
            nums = [2, 3, 0, 1, 4]
        else:
            # 随机生成
            nums = generate_random_array(100)
        
        result = solve(nums)
        
        in_data = f"{len(nums)}\n"
        in_data += " ".join(map(str, nums)) + "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
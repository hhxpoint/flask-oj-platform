import zipfile, random, os

def solve(nums):
    """跳跃游戏 - 贪心"""
    if len(nums) <= 1:
        return True
    
    max_reach = 0
    for i in range(len(nums)):
        if i > max_reach:
            return False
        max_reach = max(max_reach, i + nums[i])
        if max_reach >= len(nums) - 1:
            return True
    
    return False

def generate_reachable_array(max_n=50):
    """生成可以到达终点的数组"""
    n = random.randint(1, max_n)
    if n == 1:
        return [0]
    
    nums = [0] * n
    # 确保第一个元素足够大
    nums[0] = random.randint(1, n - 1)
    
    # 随机填充其他元素
    for i in range(1, n - 1):
        nums[i] = random.randint(0, n - i - 1)
    
    # 最后一个元素可以是任意值
    nums[n-1] = random.randint(0, 10)
    
    return nums

def generate_unreachable_array(max_n=50):
    """生成无法到达终点的数组"""
    n = random.randint(2, max_n)
    nums = [0] * n
    
    # 在某个位置设置0，使得无法继续前进
    zero_pos = random.randint(1, n - 2)
    for i in range(zero_pos):
        nums[i] = random.randint(0, zero_pos - i - 1)
    
    nums[zero_pos] = 0
    
    # 后面的元素可以是任意值
    for i in range(zero_pos + 1, n):
        nums[i] = random.randint(0, 10)
    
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
            nums = [3, 2, 1, 0, 4]
        elif i == 3:
            # 样例3
            nums = [0]
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%可达
                nums = generate_reachable_array(100)
            else:
                nums = generate_unreachable_array(100)
        
        result = solve(nums)
        
        in_data = f"{len(nums)}\n"
        in_data += " ".join(map(str, nums)) + "\n"
        
        out_data = "true\n" if result else "false\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
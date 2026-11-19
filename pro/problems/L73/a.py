import zipfile, random, os

def rob_linear(nums):
    """线性打家劫舍"""
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    
    prev2 = nums[0]
    prev1 = max(nums[0], nums[1])
    
    for i in range(2, len(nums)):
        current = max(prev1, prev2 + nums[i])
        prev2 = prev1
        prev1 = current
    
    return prev1

def solve(nums):
    """打家劫舍 II - 环形"""
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    
    # 两种情况：偷第一个不偷最后一个，或者偷最后一个不偷第一个
    return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))

def generate_random_array(max_n=50):
    """生成随机金额数组"""
    n = random.randint(1, max_n)
    return [random.randint(0, 1000) for _ in range(n)]

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [2, 3, 2]
        elif i == 2:
            # 样例2
            nums = [1, 2, 3, 1]
        elif i == 3:
            # 样例3
            nums = [2]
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
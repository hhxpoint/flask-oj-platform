import zipfile, random, os

def solve(nums):
    """最大子数组和 - Kadane算法"""
    if not nums:
        return 0
    
    max_sum = current_sum = nums[0]
    
    for i in range(1, len(nums)):
        current_sum = max(nums[i], current_sum + nums[i])
        max_sum = max(max_sum, current_sum)
    
    return max_sum

def generate_random_array(max_n=100):
    """生成随机数组"""
    n = random.randint(1, max_n)
    return [random.randint(-100, 100) for _ in range(n)]

def generate_positive_array(max_n=100):
    """生成正数数组"""
    n = random.randint(1, max_n)
    return [random.randint(1, 100) for _ in range(n)]

def generate_negative_array(max_n=100):
    """生成负数数组"""
    n = random.randint(1, max_n)
    return [random.randint(-100, -1) for _ in range(n)]

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        elif i == 2:
            # 样例2
            nums = [1]
        elif i == 3:
            # 样例3
            nums = [5, 4, -1, 7, 8]
        else:
            # 随机生成
            choice = random.random()
            if choice < 0.33:
                nums = generate_positive_array(200)
            elif choice < 0.66:
                nums = generate_negative_array(200)
            else:
                nums = generate_random_array(200)
        
        result = solve(nums)
        
        in_data = f"{len(nums)}\n"
        in_data += " ".join(map(str, nums)) + "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
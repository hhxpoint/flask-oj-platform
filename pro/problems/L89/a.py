import zipfile, random, os

def kadane(nums):
    """标准Kadane算法"""
    max_sum = current_sum = nums[0]
    for i in range(1, len(nums)):
        current_sum = max(nums[i], current_sum + nums[i])
        max_sum = max(max_sum, current_sum)
    return max_sum

def solve(nums):
    """环形子数组的最大和"""
    if len(nums) == 1:
        return nums[0]
    
    # 情况1：最大子数组不跨越边界（标准Kadane）
    max_kadane = kadane(nums)
    
    # 情况2：最大子数组跨越边界 = 总和 - 最小子数组和
    total_sum = sum(nums)
    
    # 计算最小子数组和（取反后用Kadane）
    min_kadane = -kadane([-x for x in nums])
    
    # 如果所有数都是负数，min_kadane等于total_sum，此时不能选择空子数组
    if total_sum == min_kadane:
        return max_kadane
    
    max_circular = total_sum - min_kadane
    
    return max(max_kadane, max_circular)

def generate_random_array(max_n=50):
    """生成随机数组"""
    n = random.randint(1, max_n)
    return [random.randint(-100, 100) for _ in range(n)]

def generate_circular_better_array(max_n=50):
    """生成环形情况更好的数组（首尾都是正数）"""
    n = random.randint(3, max_n)
    arr = [random.randint(1, 50)]  # 首元素正数
    for _ in range(n - 2):
        arr.append(random.randint(-50, 50))
    arr.append(random.randint(1, 50))  # 尾元素正数
    return arr

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [1, -2, 3, -2]
        elif i == 2:
            # 样例2
            nums = [5, -3, 5]
        elif i == 3:
            # 样例3
            nums = [-3, -2, -3]
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%环形更好
                nums = generate_circular_better_array(100)
            else:
                nums = generate_random_array(100)
        
        result = solve(nums)
        
        in_data = f"{len(nums)}\n"
        in_data += " ".join(map(str, nums)) + "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
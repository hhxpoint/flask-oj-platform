import zipfile, random, os

def solve(nums):
    """分割等和子集 - 动态规划"""
    total_sum = sum(nums)
    if total_sum % 2 != 0:
        return False
    
    target = total_sum // 2
    dp = [False] * (target + 1)
    dp[0] = True
    
    for num in nums:
        for j in range(target, num - 1, -1):
            dp[j] = dp[j] or dp[j - num]
    
    return dp[target]

def generate_valid_partition(max_n=50):
    """生成可以分割的数组"""
    # 先生成一半，然后复制
    n = random.randint(2, max_n)
    half_n = n // 2
    if half_n == 0:
        half_n = 1
    
    first_half = [random.randint(1, 50) for _ in range(half_n)]
    second_half = first_half[:]
    
    # 如果n是奇数，添加一个元素到任意一半
    if n % 2 == 1:
        first_half.append(random.randint(1, 50))
    
    result = first_half + second_half
    random.shuffle(result)
    return result

def generate_invalid_partition(max_n=50):
    """生成不能分割的数组"""
    n = random.randint(1, max_n)
    arr = [random.randint(1, 50) for _ in range(n)]
    # 确保总和为奇数
    if sum(arr) % 2 == 0:
        arr[0] += 1
    return arr

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [1, 5, 11, 5]
        elif i == 2:
            # 样例2
            nums = [1, 2, 3, 5]
        elif i == 3:
            # 样例3
            nums = [1]
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%有效
                nums = generate_valid_partition(100)
            else:
                nums = generate_invalid_partition(100)
        
        result = solve(nums)
        
        in_data = f"{len(nums)}\n"
        in_data += " ".join(map(str, nums)) + "\n"
        
        out_data = "true\n" if result else "false\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
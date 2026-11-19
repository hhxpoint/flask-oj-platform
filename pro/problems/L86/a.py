import zipfile, random, os

def solve(nums):
    """最长连续递增序列"""
    if not nums:
        return 0
    
    max_length = 1
    current_length = 1
    
    for i in range(1, len(nums)):
        if nums[i] > nums[i-1]:
            current_length += 1
            max_length = max(max_length, current_length)
        else:
            current_length = 1
    
    return max_length

def generate_increasing_array(max_n=50):
    """生成递增数组"""
    n = random.randint(1, max_n)
    start = random.randint(-100, 100)
    arr = [start]
    for _ in range(n - 1):
        arr.append(arr[-1] + random.randint(1, 10))
    return arr

def generate_random_array(max_n=50):
    """生成随机数组"""
    n = random.randint(1, max_n)
    return [random.randint(-1000, 1000) for _ in range(n)]

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [1, 3, 6, 7, 9, 4]
        elif i == 2:
            # 样例2
            nums = [2, 2]
        elif i == 3:
            # 样例3
            nums = [1]
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%递增
                nums = generate_increasing_array(100)
            else:
                nums = generate_random_array(100)
        
        result = solve(nums)
        
        in_data = f"{len(nums)}\n"
        in_data += " ".join(map(str, nums)) + "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
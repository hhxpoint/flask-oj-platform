import zipfile, random, os

def solve(nums):
    """最长递增子序列的个数"""
    if not nums:
        return 0
    
    n = len(nums)
    # length[i] 表示以nums[i]结尾的LIS长度
    # count[i] 表示以nums[i]结尾的LIS个数
    length = [1] * n
    count = [1] * n
    
    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i]:
                if length[j] + 1 > length[i]:
                    length[i] = length[j] + 1
                    count[i] = count[j]
                elif length[j] + 1 == length[i]:
                    count[i] += count[j]
    
    max_length = max(length)
    result = 0
    for i in range(n):
        if length[i] == max_length:
            result += count[i]
    
    return result

def generate_random_array(max_n=50):
    """生成随机数组"""
    n = random.randint(1, max_n)
    return [random.randint(-100, 100) for _ in range(n)]

def generate_duplicate_array(max_n=50):
    """生成包含重复元素的数组"""
    n = random.randint(1, max_n)
    base_val = random.randint(-50, 50)
    return [base_val] * n

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [1, 3, 5, 4, 7]
        elif i == 2:
            # 样例2
            nums = [2, 2, 2, 2, 2]
        elif i == 3:
            # 样例3
            nums = [1]
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%重复元素
                nums = generate_duplicate_array(100)
            else:
                nums = generate_random_array(100)
        
        result = solve(nums)
        
        in_data = f"{len(nums)}\n"
        in_data += " ".join(map(str, nums)) + "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
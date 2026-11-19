import zipfile, random, os

def solve(nums):
    """乘积最大子数组 - 动态规划"""
    if not nums:
        return 0
    
    max_prod = min_prod = result = nums[0]
    
    for i in range(1, len(nums)):
        if nums[i] < 0:
            max_prod, min_prod = min_prod, max_prod
        
        max_prod = max(nums[i], max_prod * nums[i])
        min_prod = min(nums[i], min_prod * nums[i])
        
        result = max(result, max_prod)
    
    return result

def generate_random_array(max_n=50):
    """生成随机数组（包含负数、零、正数）"""
    n = random.randint(1, max_n)
    arr = []
    for _ in range(n):
        choice = random.random()
        if choice < 0.3:
            arr.append(0)
        elif choice < 0.6:
            arr.append(random.randint(1, 10))
        else:
            arr.append(random.randint(-10, -1))
    return arr

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [2, 3, -2, 4]
        elif i == 2:
            # 样例2
            nums = [-2, 0, -1]
        elif i == 3:
            # 样例3
            nums = [-2]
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
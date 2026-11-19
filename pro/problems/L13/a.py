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
            n = random.randint(1, 1000)
            nums = [random.randint(-1000, 1000) for _ in range(n)]
        
        in_data = f"{len(nums)}\n" + " ".join(map(str, nums)) + "\n"
        out_data = f"{solve(nums)}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
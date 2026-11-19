import zipfile, random, os
from collections import defaultdict

def solve(nums, k):
    """和为K的子数组 - 前缀和 + 哈希表"""
    prefix_sum = 0
    count = 0
    sum_count = defaultdict(int)
    sum_count[0] = 1  # 初始前缀和为0
    
    for num in nums:
        prefix_sum += num
        # 查找是否存在前缀和为 prefix_sum - k
        count += sum_count[prefix_sum - k]
        sum_count[prefix_sum] += 1
    
    return count

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            n, k = 6, 3
            nums = [1, 1, 1, 1, 1, 1]
        elif i == 2:
            # 样例2
            n, k = 3, 3
            nums = [1, 2, 3]
        elif i == 3:
            # 样例3
            n, k = 4, 0
            nums = [1, -1, 0, 0]
        else:
            # 随机生成
            n = random.randint(1, 1000)
            k = random.randint(-1000, 1000)
            nums = [random.randint(-100, 100) for _ in range(n)]
        
        in_data = f"{n} {k}\n" + " ".join(map(str, nums)) + "\n"
        out_data = f"{solve(nums, k)}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
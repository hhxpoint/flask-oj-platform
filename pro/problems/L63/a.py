import zipfile, random, os

def solve(nums):
    """最长递增子序列 - 贪心 + 二分查找"""
    if not nums:
        return 0
    
    tails = []
    
    for num in nums:
        # 二分查找插入位置
        left, right = 0, len(tails)
        while left < right:
            mid = (left + right) // 2
            if tails[mid] < num:
                left = mid + 1
            else:
                right = mid
        
        if left == len(tails):
            tails.append(num)
        else:
            tails[left] = num
    
    return len(tails)

def generate_random_array(max_n=50):
    """生成随机数组"""
    n = random.randint(1, max_n)
    return [random.randint(-100, 100) for _ in range(n)]

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [10, 9, 2, 5, 3, 7, 101]
        elif i == 2:
            # 样例2
            nums = [0, 1, 0, 3, 2, 3]
        elif i == 3:
            # 样例3
            nums = [7, 7, 7, 7, 7]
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
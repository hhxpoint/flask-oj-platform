import zipfile, random, os

def solve(nums):
    """缺失的第一个正数 - 原地哈希"""
    n = len(nums)
    
    # 将所有非正数和大于n的数替换为n+1
    for i in range(n):
        if nums[i] <= 0 or nums[i] > n:
            nums[i] = n + 1
    
    # 使用数组本身作为哈希表，标记存在的正整数
    for i in range(n):
        num = abs(nums[i])
        if num <= n:
            nums[num - 1] = -abs(nums[num - 1])
    
    # 找到第一个未被标记的位置
    for i in range(n):
        if nums[i] > 0:
            return i + 1
    
    return n + 1

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [1, 2, 0, 3, 4, -1]
        elif i == 2:
            # 样例2
            nums = [3, 4, -1, 1]
        elif i == 3:
            # 样例3
            nums = [7, 8, 9]
        else:
            # 随机生成
            n = random.randint(1, 100)
            nums = []
            # 确保包含一些正数、负数和零
            for _ in range(n):
                if random.random() < 0.3:
                    nums.append(random.randint(-100, -1))  # 负数
                elif random.random() < 0.5:
                    nums.append(0)  # 零
                else:
                    nums.append(random.randint(1, n + 5))  # 正数
        
        original_nums = list(nums)
        result = solve(nums)
        
        in_data = f"{len(original_nums)}\n" + " ".join(map(str, original_nums)) + "\n"
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
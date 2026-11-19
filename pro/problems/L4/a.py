import zipfile, random, os

def solve(nums):
    """移动零到末尾"""
    # 统计非零元素并移动到前面
    non_zero_index = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[non_zero_index] = nums[i]
            non_zero_index += 1
    
    # 将剩余位置填充为0
    for i in range(non_zero_index, len(nums)):
        nums[i] = 0
    
    return nums

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [0, 1, 0, 3, 12]
        elif i == 2:
            # 样例2
            nums = [0, 0, 1]
        else:
            # 随机生成
            n = random.randint(1, 100)
            # 随机生成包含0和非0的数组
            nums = []
            for _ in range(n):
                if random.random() < 0.3:  # 30%概率是0
                    nums.append(0)
                else:
                    nums.append(random.randint(1, 1000))
        
        in_data = f"{len(nums)}\n" + " ".join(map(str, nums)) + "\n"
        result = solve(list(nums))  # 使用副本避免修改原数组
        out_data = " ".join(map(str, result)) + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
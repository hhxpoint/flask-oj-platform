import zipfile, random, os

def solve(nums):
    """除自身以外数组的乘积 - 左右乘积数组"""
    n = len(nums)
    answer = [1] * n
    
    # 计算左侧乘积
    for i in range(1, n):
        answer[i] = answer[i - 1] * nums[i - 1]
    
    # 计算右侧乘积并合并
    right_product = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= right_product
        right_product *= nums[i]
    
    return answer

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [1, 2, 3, 4, 5, 6]
        elif i == 2:
            # 样例2 (修正为4个元素)
            nums = [-1, 1, 0, -3]
        elif i == 3:
            # 样例3
            nums = [2, 3, 4]
        else:
            # 随机生成
            n = random.randint(2, 100)
            nums = []
            # 确保包含一些0来测试边界情况
            if random.random() < 0.3:
                zero_count = random.randint(1, min(3, n))
                nums = [0] * zero_count
                nums.extend([random.randint(-30, 30) for _ in range(n - zero_count)])
            else:
                nums = [random.randint(-30, 30) for _ in range(n)]
            random.shuffle(nums)
        
        in_data = f"{len(nums)}\n" + " ".join(map(str, nums)) + "\n"
        result = solve(nums)
        out_data = " ".join(map(str, result)) + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
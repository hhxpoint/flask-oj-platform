import zipfile, random, os

def solve(nums):
    """三数之和"""
    nums.sort()
    result = []
    n = len(nums)
    
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        
        left, right = i + 1, n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                result.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1
                right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1
    
    return result

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [-1, 0, 1, 2, -1, -4]
        elif i == 2:
            # 样例2
            nums = [0, 1, 1]
        elif i == 3:
            # 样例3
            nums = [0, 0, 0]
        else:
            # 随机生成
            n = random.randint(0, 100)
            if n == 0:
                nums = []
            else:
                # 确保有一定概率有解
                nums = []
                # 添加一些可能组成0的数字
                if random.random() < 0.5:
                    # 添加 -a, 0, a 的组合
                    a = random.randint(1, 100)
                    nums.extend([-a, 0, a])
                    n -= 3
                
                # 填充剩余数字
                for _ in range(max(0, n)):
                    nums.append(random.randint(-100, 100))
        
        in_data = f"{len(nums)}\n" + " ".join(map(str, nums)) + "\n"
        triplets = solve(nums)
        out_data = ""
        for triplet in sorted(triplets):
            out_data += " ".join(map(str, triplet)) + "\n"
        if not out_data:
            out_data = "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
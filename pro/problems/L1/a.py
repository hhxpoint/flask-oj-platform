import zipfile, random, os

def solve(nums, target):
    """返回两数之和的下标"""
    hashmap = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in hashmap:
            return [hashmap[complement], i]
        hashmap[num] = i
    return [-1, -1]  # 理论上不会到达这里

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            n, target = 4, 9
            nums = [2, 7, 11, 15]
        elif i == 2:
            # 样例2
            n, target = 3, 6
            nums = [3, 2, 4]
        elif i == 3:
            # 样例3
            n, target = 2, 6
            nums = [3, 3]
        else:
            # 随机生成
            n = random.randint(2, 1000)
            target = random.randint(-1000, 1000)
            # 确保有解
            idx1 = random.randint(0, n-1)
            idx2 = random.randint(0, n-1)
            while idx2 == idx1:
                idx2 = random.randint(0, n-1)
            val1 = random.randint(-1000, 1000)
            val2 = target - val1
            nums = [random.randint(-1000, 1000) for _ in range(n)]
            nums[idx1] = val1
            nums[idx2] = val2
        
        in_data = f"{n} {target}\n" + " ".join(map(str, nums)) + "\n"
        ans = solve(nums, target)
        out_data = f"{ans[0]} {ans[1]}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
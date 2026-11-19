import zipfile, random, os

def solve(nums):
    """子集 II - 回溯法"""
    def backtrack(start, path):
        result.append(path[:])
        
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i-1]:
                continue
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    
    nums.sort()
    result = []
    backtrack(0, [])
    return result

def generate_random_array(max_n=10):
    """生成随机数组（可能包含重复元素）"""
    n = random.randint(0, max_n)
    if n == 0:
        return []
    
    # 生成包含重复元素的数组
    values = []
    unique_count = random.randint(1, min(n, 5))
    unique_values = [random.randint(-5, 5) for _ in range(unique_count)]
    
    for _ in range(n):
        values.append(random.choice(unique_values))
    
    return values

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [1, 2, 2]
        elif i == 2:
            # 样例2
            nums = [0]
        elif i == 3:
            # 样例3
            nums = []
        else:
            # 随机生成
            nums = generate_random_array(8)
        
        result = solve(nums)
        
        # 对结果进行排序以保证一致性
        result.sort()
        
        in_data = f"{len(nums)}\n"
        if nums:
            in_data += " ".join(map(str, nums)) + "\n"
        else:
            in_data += "\n"
        
        out_data = ""
        for subset in result:
            if subset:
                out_data += " ".join(map(str, subset)) + "\n"
            else:
                out_data += "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
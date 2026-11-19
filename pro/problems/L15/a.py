import zipfile, random, os

def solve(nums, k):
    """轮转数组 - 三次反转"""
    if not nums or k == 0:
        return nums
    
    n = len(nums)
    k = k % n  # 处理k大于n的情况
    
    def reverse(arr, start, end):
        while start < end:
            arr[start], arr[end] = arr[end], arr[start]
            start += 1
            end -= 1
    
    # 三次反转：整体反转，前k个反转，后n-k个反转
    reverse(nums, 0, n - 1)
    reverse(nums, 0, k - 1)
    reverse(nums, k, n - 1)
    
    return nums

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            n, k = 7, 3
            nums = [1, 2, 3, 4, 5, 6, 7]
        elif i == 2:
            # 样例2
            n, k = 6, 2
            nums = [-1, -100, 3, 99, 1, 2]
        elif i == 3:
            # 样例3
            n, k = 3, 0
            nums = [1, 2, 3]
        else:
            # 随机生成
            n = random.randint(1, 1000)
            k = random.randint(0, 1000)
            nums = [random.randint(-1000000, 1000000) for _ in range(n)]
        
        original_nums = list(nums)  # 保存原始数组用于输入
        result = solve(nums, k)
        
        in_data = f"{n} {k}\n" + " ".join(map(str, original_nums)) + "\n"
        out_data = " ".join(map(str, result)) + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
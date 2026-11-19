import zipfile, random, os

def solve(nums1, nums2):
    """最长重复子数组 - 动态规划"""
    m, n = len(nums1), len(nums2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    max_length = 0
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if nums1[i-1] == nums2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
                max_length = max(max_length, dp[i][j])
    
    return max_length

def generate_common_subarray(max_len=50):
    """生成有公共子数组的两个数组"""
    # 先生成公共子数组
    common_len = random.randint(1, max_len // 2)
    common = [random.randint(0, 100) for _ in range(common_len)]
    
    # 在common前后添加随机元素
    prefix1 = [random.randint(0, 100) for _ in range(random.randint(0, 20))]
    suffix1 = [random.randint(0, 100) for _ in range(random.randint(0, 20))]
    nums1 = prefix1 + common + suffix1
    
    prefix2 = [random.randint(0, 100) for _ in range(random.randint(0, 20))]
    suffix2 = [random.randint(0, 100) for _ in range(random.randint(0, 20))]
    nums2 = prefix2 + common + suffix2
    
    return nums1, nums2

def generate_random_arrays(max_len=50):
    """生成随机数组对"""
    n1 = random.randint(1, max_len)
    n2 = random.randint(1, max_len)
    nums1 = [random.randint(0, 100) for _ in range(n1)]
    nums2 = [random.randint(0, 100) for _ in range(n2)]
    return nums1, nums2

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums1 = [1, 2, 3, 2, 1]
            nums2 = [3, 2, 1, 4]
        elif i == 2:
            # 样例2
            nums1 = [0, 0, 0]
            nums2 = [0, 0, 0]
        elif i == 3:
            # 样例3
            nums1 = [1, 2, 3]
            nums2 = [3, 2, 1]
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%有公共子数组
                nums1, nums2 = generate_common_subarray(100)
            else:
                nums1, nums2 = generate_random_arrays(100)
        
        result = solve(nums1, nums2)
        
        in_data = f"{len(nums1)}\n"
        in_data += " ".join(map(str, nums1)) + "\n"
        in_data += f"{len(nums2)}\n"
        in_data += " ".join(map(str, nums2)) + "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
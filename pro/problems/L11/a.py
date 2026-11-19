import zipfile, random, os
from collections import deque

def solve(nums, k):
    """滑动窗口最大值 - 单调队列"""
    if not nums or k == 0:
        return []
    
    result = []
    dq = deque()  # 存储索引
    
    for i in range(len(nums)):
        # 移除超出窗口的元素
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        
        # 移除比当前元素小的元素（维护单调递减）
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()
        
        dq.append(i)
        
        # 当窗口大小达到k时，记录最大值
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            n, k = 8, 3
            nums = [1, 3, -1, -3, 5, 3, 6, 7]
        elif i == 2:
            # 样例2
            n, k = 3, 1
            nums = [1, -1, -1]
        elif i == 3:
            # 样例3
            n, k = 6, 2
            nums = [1, 2, 3, 4, 5, 6]
        else:
            # 随机生成
            n = random.randint(1, 1000)
            k = random.randint(1, n)
            nums = [random.randint(-1000, 1000) for _ in range(n)]
        
        in_data = f"{n} {k}\n" + " ".join(map(str, nums)) + "\n"
        max_values = solve(nums, k)
        out_data = " ".join(map(str, max_values)) + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
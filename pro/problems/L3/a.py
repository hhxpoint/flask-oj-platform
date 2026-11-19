import zipfile, random, os

def solve(nums):
    """最长连续序列"""
    if not nums:
        return 0
    
    num_set = set(nums)
    longest_streak = 0
    
    for num in num_set:
        if num - 1 not in num_set:
            current_num = num
            current_streak = 1
            
            while current_num + 1 in num_set:
                current_num += 1
                current_streak += 1
                
            longest_streak = max(longest_streak, current_streak)
    
    return longest_streak

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [100, 4, 200, 1, 3, 2]
        elif i == 2:
            # 样例2
            nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
        elif i == 3:
            # 空数组
            nums = []
        else:
            # 随机生成
            n = random.randint(0, 100)
            if n == 0:
                nums = []
            else:
                # 创建一些连续序列
                sequences = []
                num_sequences = random.randint(1, 5)
                for _ in range(num_sequences):
                    start = random.randint(-100, 100)
                    length = random.randint(1, 20)
                    seq = list(range(start, start + length))
                    sequences.extend(seq)
                
                # 添加一些随机数
                extra_count = random.randint(0, 20)
                for _ in range(extra_count):
                    sequences.append(random.randint(-1000, 1000))
                
                # 打乱并去重
                nums = list(set(sequences))
                random.shuffle(nums)
                # 如果超过n个，截断
                if len(nums) > n:
                    nums = nums[:n]
        
        if nums:
            in_data = f"{len(nums)}\n" + " ".join(map(str, nums)) + "\n"
        else:
            in_data = "0\n\n"
        out_data = f"{solve(nums)}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
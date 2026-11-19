import zipfile, random, os
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        self.cache = OrderedDict()
        self.capacity = capacity
    
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        # 移动到末尾表示最近使用
        self.cache.move_to_end(key)
        return self.cache[key]
    
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            # 更新值并移动到末尾
            self.cache.move_to_end(key)
        elif len(self.cache) >= self.capacity:
            # 删除最久未使用的（开头）
            self.cache.popitem(last=False)
        self.cache[key] = value

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            operations = [
                (1, 1, 1),
                (1, 2, 2),
                (0, 1),
                (1, 3, 3),
                (0, 2),
                (1, 4, 4),
                (0, 1),
                (0, 3),
                (0, 4),
                (1, 5, 5),
                (0, 2)
            ]
            capacity = 2
        elif i == 2:
            # 样例2
            operations = [
                (1, 1, 1),
                (1, 2, 2),
                (0, 1),
                (0, 2),
                (1, 3, 3),
                (0, 2)
            ]
            capacity = 1
        else:
            # 随机生成
            n = random.randint(5, 15)
            capacity = random.randint(1, 5)
            operations = []
            used_keys = set()
            
            for _ in range(n):
                if random.random() < 0.5:  # get操作
                    if used_keys and random.random() < 0.7:
                        # 70%概率获取已存在的key
                        key = random.choice(list(used_keys))
                    else:
                        # 30%概率获取不存在的key
                        key = random.randint(100, 200)
                    operations.append((0, key))
                else:  # put操作
                    key = random.randint(1, 50)
                    value = random.randint(1, 100)
                    operations.append((1, key, value))
                    used_keys.add(key)
        
        # 模拟操作
        lru_cache = LRUCache(capacity)
        output_lines = []
        
        for op in operations:
            if op[0] == 0:  # get
                result = lru_cache.get(op[1])
                output_lines.append(str(result))
            else:  # put
                lru_cache.put(op[1], op[2])
                # put操作不输出
        
        # 输入格式
        in_data = f"{len(operations)} {capacity}\n"
        for op in operations:
            if op[0] == 0:
                in_data += f"0 {op[1]}\n"
            else:
                in_data += f"1 {op[1]} {op[2]}\n"
        
        out_data = "\n".join(output_lines)
        if output_lines:
            out_data += "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
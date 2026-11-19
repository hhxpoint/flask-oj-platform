import zipfile, random, os
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(root):
    """二叉树的最大深度 - BFS"""
    if not root:
        return 0
    
    queue = deque([root])
    depth = 0
    
    while queue:
        depth += 1
        level_size = len(queue)
        
        for _ in range(level_size):
            node = queue.popleft()
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    
    return depth

def build_tree_from_level_order(values):
    """根据层序遍历序列构建二叉树"""
    if not values or values[0] == "null":
        return None
    
    root = TreeNode(int(values[0]))
    queue = [root]
    i = 1
    
    while queue and i < len(values):
        node = queue.pop(0)
        
        # 左子节点
        if i < len(values) and values[i] != "null":
            node.left = TreeNode(int(values[i]))
            queue.append(node.left)
        i += 1
        
        # 右子节点
        if i < len(values) and values[i] != "null":
            node.right = TreeNode(int(values[i]))
            queue.append(node.right)
        i += 1
    
    return root

def generate_random_tree(max_nodes=20):
    """生成随机二叉树的层序遍历序列"""
    if max_nodes == 0:
        return []
    
    n = random.randint(1, max_nodes)
    values = [str(random.randint(1, 100))]
    
    for _ in range(n - 1):
        if random.random() < 0.6:  # 60%概率有值
            values.append(str(random.randint(1, 100)))
        else:
            values.append("null")
    
    return values

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            values = ["3", "9", "20", "null", "null", "15", "7"]
        elif i == 2:
            # 样例2
            values = ["1", "null", "2"]
        elif i == 3:
            # 样例3
            values = []
        else:
            # 随机生成
            values = generate_random_tree(30)
        
        root = build_tree_from_level_order(values)
        result = solve(root)
        
        in_data = f"{len(values)}\n"
        if values:
            in_data += " ".join(values) + "\n"
        else:
            in_data += "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
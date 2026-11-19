import zipfile, random, os
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(root):
    """翻转二叉树 - 递归"""
    if not root:
        return None
    
    # 交换左右子树
    root.left, root.right = root.right, root.left
    
    # 递归翻转左右子树
    solve(root.left)
    solve(root.right)
    
    return root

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

def tree_to_level_order(root):
    """将二叉树转换为层序遍历序列"""
    if not root:
        return []
    
    result = []
    queue = deque([root])
    
    while queue:
        node = queue.popleft()
        if node:
            result.append(str(node.val))
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append("null")
    
    # 移除末尾的null
    while result and result[-1] == "null":
        result.pop()
    
    return result

def generate_random_tree(max_nodes=15):
    """生成随机二叉树的层序遍历序列"""
    if max_nodes == 0:
        return []
    
    n = random.randint(1, max_nodes)
    values = [str(random.randint(1, 100))]
    
    for _ in range(n - 1):
        if random.random() < 0.7:  # 70%概率有值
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
            values = ["4", "2", "7", "1", "3", "6", "9"]
        elif i == 2:
            # 样例2
            values = ["2", "1", "3"]
        elif i == 3:
            # 样例3
            values = []
        else:
            # 随机生成
            values = generate_random_tree(20)
        
        root = build_tree_from_level_order(values)
        flipped_root = solve(root)
        result_values = tree_to_level_order(flipped_root)
        
        in_data = f"{len(values)}\n"
        if values:
            in_data += " ".join(values) + "\n"
        else:
            in_data += "\n"
        
        if result_values:
            out_data = " ".join(result_values) + "\n"
        else:
            out_data = "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
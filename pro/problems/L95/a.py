import zipfile, random, os
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(n):
    """不同的二叉搜索树 II - 递归"""
    if n == 0:
        return []
    
    def generate_trees(start, end):
        if start > end:
            return [None]
        
        all_trees = []
        for i in range(start, end + 1):
            left_trees = generate_trees(start, i - 1)
            right_trees = generate_trees(i + 1, end)
            
            for left in left_trees:
                for right in right_trees:
                    root = TreeNode(i)
                    root.left = left
                    root.right = right
                    all_trees.append(root)
        
        return all_trees
    
    return generate_trees(1, n)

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

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            n = 3
        elif i == 2:
            # 样例2
            n = 1
        elif i == 3:
            # 样例3
            n = 0
        else:
            # 随机生成
            n = random.randint(0, 6)
        
        trees = solve(n)
        trees_level_orders = []
        
        for tree in trees:
            level_order = tree_to_level_order(tree)
            trees_level_orders.append(level_order)
        
        # 按字典序排序
        trees_level_orders.sort()
        
        in_data = f"{n}\n"
        out_data = ""
        for level_order in trees_level_orders:
            if level_order:
                out_data += " ".join(level_order) + "\n"
            else:
                out_data += "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
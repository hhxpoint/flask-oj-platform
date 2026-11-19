import zipfile, random, os

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(root):
    """二叉树展开为链表 - 前序遍历"""
    if not root:
        return None
    
    stack = [root]
    prev = None
    
    while stack:
        current = stack.pop()
        
        if prev:
            prev.left = None
            prev.right = current
        
        # 先压入右子树，再压入左子树（栈的特性）
        if current.right:
            stack.append(current.right)
        if current.left:
            stack.append(current.left)
        
        prev = current
    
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

def tree_to_flattened_level_order(root):
    """将展开的链表转换为层序遍历序列"""
    if not root:
        return []
    
    result = []
    current = root
    
    while current:
        result.append(str(current.val))
        result.append("null")  # left is always null
        current = current.right
    
    # 移除最后一个"null"
    if result:
        result.pop()
    
    return result

def generate_random_tree(max_nodes=15):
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
            values = ["1", "2", "5", "3", "4", "null", "6"]
        elif i == 2:
            # 样例2
            values = ["0"]
        elif i == 3:
            # 样例3
            values = []
        else:
            # 随机生成
            values = generate_random_tree(20)
        
        root = build_tree_from_level_order(values)
        solve(root)  # 原地修改
        result_values = tree_to_flattened_level_order(root)
        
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
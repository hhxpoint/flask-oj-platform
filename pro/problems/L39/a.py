import zipfile, random, os

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(root):
    """对称二叉树 - 递归比较"""
    def is_mirror(left, right):
        if not left and not right:
            return True
        if not left or not right:
            return False
        return (left.val == right.val and 
                is_mirror(left.left, right.right) and 
                is_mirror(left.right, right.left))
    
    if not root:
        return True
    return is_mirror(root.left, root.right)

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

def generate_symmetric_tree(max_depth=4):
    """生成对称二叉树"""
    if max_depth == 0:
        return []
    
    # 随机生成对称树
    values = ["1"]  # 根节点
    level = 1
    current_nodes = [0]  # 当前层的节点索引
    
    while level < max_depth and current_nodes:
        next_nodes = []
        for _ in range(len(current_nodes)):
            if random.random() < 0.8:  # 80%概率添加子节点
                left_val = str(random.randint(1, 100))
                right_val = left_val  # 对称，左右值相同
                values.extend([left_val, right_val])
                next_nodes.extend([len(values)-2, len(values)-1])
            else:
                values.extend(["null", "null"])
        current_nodes = next_nodes
        level += 1
    
    return values

def generate_asymmetric_tree(max_nodes=15):
    """生成非对称二叉树"""
    if max_nodes == 0:
        return []
    
    n = random.randint(1, max_nodes)
    values = [str(random.randint(1, 100))]
    
    for _ in range(n - 1):
        if random.random() < 0.6:  # 60%概率有值
            values.append(str(random.randint(1, 100)))
        else:
            values.append("null")
    
    # 确保不对称：随机修改一个位置
    if len(values) > 1:
        idx = random.randint(1, len(values) - 1)
        if values[idx] != "null":
            values[idx] = str(int(values[idx]) + 1)
    
    return values

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1: 对称
            values = ["1", "2", "2", "3", "4", "4", "3"]
        elif i == 2:
            # 样例2: 不对称
            values = ["1", "2", "2", "null", "3", "null", "3"]
        elif i == 3:
            # 样例3: 单节点
            values = ["1"]
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%对称
                values = generate_symmetric_tree(5)
            else:
                values = generate_asymmetric_tree(20)
        
        root = build_tree_from_level_order(values)
        result = solve(root)
        
        in_data = f"{len(values)}\n"
        if values:
            in_data += " ".join(values) + "\n"
        else:
            in_data += "\n"
        
        out_data = "true\n" if result else "false\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
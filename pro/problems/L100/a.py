import zipfile, random, os

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(p, q):
    """相同的树 - 递归比较"""
    if not p and not q:
        return True
    if not p or not q:
        return False
    if p.val != q.val:
        return False
    return solve(p.left, q.left) and solve(p.right, q.right)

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

def generate_same_trees(max_nodes=15):
    """生成相同的两棵树"""
    n = random.randint(0, max_nodes)
    if n == 0:
        return [], []
    
    values = [str(random.randint(-50, 50))]
    for _ in range(n - 1):
        if random.random() < 0.6:  # 60%概率有值
            values.append(str(random.randint(-50, 50)))
        else:
            values.append("null")
    
    return values, values[:]

def generate_different_trees(max_nodes=15):
    """生成不同的两棵树"""
    tree1, _ = generate_same_trees(max_nodes)
    if not tree1:
        return [], ["1"]
    
    tree2 = tree1[:]
    # 随机修改一个节点
    non_null_indices = [i for i, val in enumerate(tree2) if val != "null"]
    if non_null_indices:
        idx = random.choice(non_null_indices)
        current_val = int(tree2[idx])
        tree2[idx] = str(current_val + random.choice([-10, 10]))
    else:
        # 如果都是null，添加一个节点
        tree2.append("1")
    
    return tree1, tree2

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1: 相同
            tree1 = ["1", "2", "3"]
            tree2 = ["1", "2", "3"]
        elif i == 2:
            # 样例2: 不同
            tree1 = ["1", "2"]
            tree2 = ["1", "null", "2"]
        elif i == 3:
            # 样例3: 相同（单节点）
            tree1 = ["1"]
            tree2 = ["1"]
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%相同
                tree1, tree2 = generate_same_trees(20)
            else:
                tree1, tree2 = generate_different_trees(20)
        
        root1 = build_tree_from_level_order(tree1)
        root2 = build_tree_from_level_order(tree2)
        result = solve(root1, root2)
        
        in_data = f"{len(tree1)}\n"
        if tree1:
            in_data += " ".join(tree1) + "\n"
        else:
            in_data += "\n"
        in_data += f"{len(tree2)}\n"
        if tree2:
            in_data += " ".join(tree2) + "\n"
        else:
            in_data += "\n"
        
        out_data = "true\n" if result else "false\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
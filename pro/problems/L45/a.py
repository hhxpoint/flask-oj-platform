import zipfile, random, os

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(root, p_val, q_val):
    """二叉树的最近公共祖先"""
    def find_lca(node):
        if not node:
            return None
        
        # 如果当前节点是p或q，直接返回
        if node.val == p_val or node.val == q_val:
            return node
        
        # 在左右子树中查找
        left = find_lca(node.left)
        right = find_lca(node.right)
        
        # 如果左右子树都找到了，当前节点就是LCA
        if left and right:
            return node
        
        # 否则返回非空的那个
        return left if left else right
    
    lca_node = find_lca(root)
    return lca_node.val if lca_node else None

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

def get_all_values(root):
    """获取二叉树中所有节点的值"""
    if not root:
        return []
    
    result = []
    stack = [root]
    
    while stack:
        node = stack.pop()
        result.append(node.val)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    
    return result

def generate_random_tree(max_nodes=15):
    """生成随机二叉树的层序遍历序列"""
    if max_nodes == 0:
        return []
    
    n = random.randint(1, max_nodes)
    values = [str(random.randint(-100, 100))]
    
    for _ in range(n - 1):
        if random.random() < 0.6:  # 60%概率有值
            values.append(str(random.randint(-100, 100)))
        else:
            values.append("null")
    
    return values

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            values = ["3", "5", "1", "6", "2", "0", "8", "null", "null", "7", "4"]
            p_val, q_val = 2, 8
        elif i == 2:
            # 样例2
            values = ["3", "5", "1", "6", "2", "0", "8", "null", "null", "7", "4"]
            p_val, q_val = 5, 4
        elif i == 3:
            # 样例3
            values = ["1", "2", "3"]
            p_val, q_val = 1, 3
        else:
            # 随机生成
            values = generate_random_tree(20)
            root = build_tree_from_level_order(values)
            all_vals = get_all_values(root)
            if len(all_vals) >= 2:
                p_val, q_val = random.sample(all_vals, 2)
            elif len(all_vals) == 1:
                p_val = q_val = all_vals[0]
            else:
                p_val = q_val = 0
        
        root = build_tree_from_level_order(values)
        result = solve(root, p_val, q_val)
        
        in_data = f"{len(values)} {p_val} {q_val}\n"
        if values:
            in_data += " ".join(values) + "\n"
        else:
            in_data += "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
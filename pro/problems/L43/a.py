import zipfile, random, os

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(root):
    """验证二叉搜索树 - 中序遍历"""
    def inorder(node):
        nonlocal prev
        if not node:
            return True
        
        if not inorder(node.left):
            return False
        
        if prev is not None and node.val <= prev:
            return False
        prev = node.val
        
        return inorder(node.right)
    
    prev = None
    return inorder(root)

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

def generate_valid_bst(max_nodes=15):
    """生成有效的二叉搜索树"""
    if max_nodes == 0:
        return []
    
    # 先生成有序数组，然后随机选择根节点构建BST
    n = random.randint(1, max_nodes)
    values = sorted([random.randint(-100, 100) for _ in range(n)])
    
    def build_bst_from_sorted(arr):
        if not arr:
            return []
        
        if len(arr) == 1:
            return [str(arr[0])]
        
        # 随机选择根节点位置（偏向中间）
        mid_choices = list(range(max(0, len(arr)//3), min(len(arr), 2*len(arr)//3 + 1)))
        mid = random.choice(mid_choices)
        
        root_val = str(arr[mid])
        left_arr = arr[:mid]
        right_arr = arr[mid+1:]
        
        left_tree = build_bst_from_sorted(left_arr)
        right_tree = build_bst_from_sorted(right_arr)
        
        # 构建层序遍历序列
        result = [root_val]
        max_len = max(len(left_tree), len(right_tree))
        
        for i in range(max_len):
            if i < len(left_tree):
                result.append(left_tree[i])
            else:
                result.append("null")
            if i < len(right_tree):
                result.append(right_tree[i])
            else:
                result.append("null")
        
        return result
    
    return build_bst_from_sorted(values)

def generate_invalid_bst(max_nodes=15):
    """生成无效的二叉搜索树"""
    if max_nodes == 0:
        return []
    
    # 先生成有效BST，然后随机破坏一个节点
    valid_tree = generate_valid_bst(max_nodes)
    if not valid_tree:
        return []
    
    # 找到一个非null节点并修改其值
    non_null_indices = [i for i, val in enumerate(valid_tree) if val != "null"]
    if non_null_indices:
        idx = random.choice(non_null_indices)
        current_val = int(valid_tree[idx])
        # 修改为违反BST规则的值
        valid_tree[idx] = str(current_val + random.choice([-100, 100]))
    
    return valid_tree

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1: 有效BST
            values = ["2", "1", "3"]
        elif i == 2:
            # 样例2: 无效BST
            values = ["5", "1", "4", "null", "null", "3", "6"]
        elif i == 3:
            # 样例3: 无效BST（右子树中有小于根的值）
            values = ["5", "4", "6", "null", "null", "3", "7"]
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%有效
                values = generate_valid_bst(20)
            else:
                values = generate_invalid_bst(20)
        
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
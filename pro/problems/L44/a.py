import zipfile, random, os

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(root, k):
    """二叉搜索树中第K小的元素 - 中序遍历"""
    def inorder(node):
        nonlocal count, result
        if not node or result is not None:
            return
        
        inorder(node.left)
        
        count += 1
        if count == k:
            result = node.val
            return
        
        inorder(node.right)
    
    count = 0
    result = None
    inorder(root)
    return result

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

def generate_bst(max_nodes=15):
    """生成二叉搜索树的层序遍历序列"""
    if max_nodes == 0:
        return []
    
    n = random.randint(1, max_nodes)
    values = sorted([random.randint(-100, 100) for _ in range(n)])
    
    def build_bst_from_sorted(arr):
        if not arr:
            return []
        
        mid = len(arr) // 2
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

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            values = ["3", "1", "4", "null", "2"]
            k = 3
        elif i == 2:
            # 样例2
            values = ["5", "3", "6", "2", "4", "null", "null", "1"]
            k = 1
        elif i == 3:
            # 样例3
            values = ["2", "1", "3"]
            k = 2
        else:
            # 随机生成
            values = generate_bst(20)
            if values:
                k = random.randint(1, len([v for v in values if v != "null"]))
            else:
                k = 1
        
        root = build_tree_from_level_order(values)
        result = solve(root, k)
        
        in_data = f"{len(values)} {k}\n"
        if values:
            in_data += " ".join(values) + "\n"
        else:
            in_data += "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
import zipfile, random, os
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(root):
    """恢复二叉搜索树 - 中序遍历找错误节点"""
    def inorder(node):
        if not node:
            return
        
        inorder(node.left)
        if inorder.prev and node.val < inorder.prev.val:
            if not inorder.first:
                inorder.first = inorder.prev
            inorder.second = node
        inorder.prev = node
        inorder(node.right)
    
    inorder.prev = None
    inorder.first = None
    inorder.second = None
    
    inorder(root)
    
    # 交换两个错误节点的值
    if inorder.first and inorder.second:
        inorder.first.val, inorder.second.val = inorder.second.val, inorder.first.val
    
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

def generate_broken_bst(max_nodes=15):
    """生成被破坏的BST（交换两个节点）"""
    # 先生成有效的BST
    n = random.randint(2, max_nodes)
    values = sorted([random.randint(-50, 50) for _ in range(n)])
    
    def build_valid_bst(arr):
        if not arr:
            return []
        mid = len(arr) // 2
        root_val = str(arr[mid])
        left_arr = arr[:mid]
        right_arr = arr[mid+1:]
        left_tree = build_valid_bst(left_arr)
        right_tree = build_valid_bst(right_arr)
        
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
    
    valid_tree = build_valid_bst(values)
    if len(valid_tree) < 2:
        return valid_tree
    
    # 找到所有非null节点
    non_null_indices = [i for i, val in enumerate(valid_tree) if val != "null"]
    if len(non_null_indices) >= 2:
        # 随机选择两个节点交换
        idx1, idx2 = random.sample(non_null_indices, 2)
        broken_tree = valid_tree[:]
        broken_tree[idx1], broken_tree[idx2] = broken_tree[idx2], broken_tree[idx1]
        return broken_tree
    
    return valid_tree

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            values = ["1", "3", "null", "null", "2"]
        elif i == 2:
            # 样例2
            values = ["3", "1", "4", "null", "null", "2"]
        else:
            # 随机生成
            values = generate_broken_bst(20)
        
        root = build_tree_from_level_order(values)
        recovered_root = solve(root)
        result_values = tree_to_level_order(recovered_root)
        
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
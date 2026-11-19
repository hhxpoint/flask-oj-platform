import zipfile, random, os
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(preorder, inorder):
    """从前序与中序遍历序列构造二叉树"""
    if not preorder or not inorder:
        return None
    
    # 创建中序遍历的值到索引的映射
    inorder_map = {val: idx for idx, val in enumerate(inorder)}
    
    def build_tree(pre_start, pre_end, in_start, in_end):
        if pre_start > pre_end or in_start > in_end:
            return None
        
        # 前序遍历的第一个元素是根节点
        root_val = preorder[pre_start]
        root = TreeNode(root_val)
        
        # 在中序遍历中找到根节点的位置
        in_root = inorder_map[root_val]
        left_subtree_size = in_root - in_start
        
        # 递归构建左右子树
        root.left = build_tree(
            pre_start + 1, 
            pre_start + left_subtree_size,
            in_start, 
            in_root - 1
        )
        root.right = build_tree(
            pre_start + left_subtree_size + 1,
            pre_end,
            in_root + 1,
            in_end
        )
        
        return root
    
    return build_tree(0, len(preorder) - 1, 0, len(inorder) - 1)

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

def generate_tree_traversals(max_nodes=15):
    """生成二叉树的前序和中序遍历序列"""
    if max_nodes == 0:
        return [], []
    
    # 先生成随机的层序遍历序列
    n = random.randint(1, max_nodes)
    values = random.sample(range(-100, 100), n)  # 确保无重复
    
    def build_random_tree(vals):
        if not vals:
            return None
        
        # 随机选择根节点
        root_idx = random.randint(0, len(vals) - 1)
        root = TreeNode(vals[root_idx])
        
        # 分割左右子树
        left_vals = vals[:root_idx]
        right_vals = vals[root_idx + 1:]
        
        # 递归构建
        if left_vals:
            root.left = build_random_tree(left_vals)
        if right_vals:
            root.right = build_random_tree(right_vals)
        
        return root
    
    def get_preorder(node):
        if not node:
            return []
        return [node.val] + get_preorder(node.left) + get_preorder(node.right)
    
    def get_inorder(node):
        if not node:
            return []
        return get_inorder(node.left) + [node.val] + get_inorder(node.right)
    
    tree = build_random_tree(values)
    preorder = get_preorder(tree)
    inorder = get_inorder(tree)
    
    return preorder, inorder

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            preorder = [3, 9, 20, 15, 7]
            inorder = [9, 3, 15, 20, 7]
        elif i == 2:
            # 样例2
            preorder = [-1]
            inorder = [-1]
        elif i == 3:
            # 样例3
            preorder = [1, 2, 4, 5, 3]
            inorder = [4, 2, 5, 1, 3]
        else:
            # 随机生成
            preorder, inorder = generate_tree_traversals(20)
        
        root = solve(preorder, inorder)
        result_values = tree_to_level_order(root)
        
        in_data = f"{len(preorder)}\n"
        in_data += " ".join(map(str, preorder)) + "\n"
        in_data += " ".join(map(str, inorder)) + "\n"
        
        if result_values:
            out_data = " ".join(result_values) + "\n"
        else:
            out_data = "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
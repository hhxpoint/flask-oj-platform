import zipfile, random, os

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class BSTIterator:
    def __init__(self, root):
        self.stack = []
        self._leftmost_inorder(root)
    
    def _leftmost_inorder(self, node):
        while node:
            self.stack.append(node)
            node = node.left
    
    def next(self):
        topmost_node = self.stack.pop()
        if topmost_node.right:
            self._leftmost_inorder(topmost_node.right)
        return topmost_node.val
    
    def hasNext(self):
        return len(self.stack) > 0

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

def get_inorder_sequence(root):
    """获取BST的中序遍历序列"""
    result = []
    def inorder(node):
        if node:
            inorder(node.left)
            result.append(node.val)
            inorder(node.right)
    inorder(root)
    return result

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
            values = ["7", "3", "15", "null", "null", "9", "20"]
            operations = [1, 1, 0, 1, 0, 1, 1]
        elif i == 2:
            # 样例2
            values = ["2", "1", "3"]
            operations = [1, 0, 1]
        else:
            # 随机生成
            values = generate_bst(20)
            root = build_tree_from_level_order(values)
            inorder_seq = get_inorder_sequence(root)
            
            # 生成随机操作序列
            operations = []
            num_next_calls = min(len(inorder_seq), random.randint(1, 10))
            for j in range(num_next_calls):
                operations.append(1)  # next()
                if j < num_next_calls - 1:
                    operations.append(0)  # hasNext()
            
            # 如果没有元素，只测试hasNext
            if not inorder_seq:
                operations = [0]
        
        root = build_tree_from_level_order(values)
        iterator = BSTIterator(root)
        output_lines = []
        
        for op in operations:
            if op == 0:  # hasNext
                result = iterator.hasNext()
                output_lines.append("true" if result else "false")
            else:  # next
                result = iterator.next()
                output_lines.append(str(result))
        
        in_data = f"{len(values)} {len(operations)}\n"
        if values:
            in_data += " ".join(values) + "\n"
        else:
            in_data += "\n"
        
        for op in operations:
            in_data += f"{op}\n"
        
        out_data = "\n".join(output_lines) + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
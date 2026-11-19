import zipfile, random, os

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(root):
    """完全二叉树的节点个数 - 利用完全二叉树性质"""
    if not root:
        return 0
    
    # 计算左子树和右子树的高度
    def get_height(node):
        height = 0
        while node:
            height += 1
            node = node.left
        return height
    
    left_height = get_height(root.left)
    right_height = get_height(root.right)
    
    if left_height == right_height:
        # 左子树是满二叉树
        return (1 << left_height) + solve(root.right)
    else:
        # 右子树是满二叉树
        return (1 << right_height) + solve(root.left)

def build_complete_tree_from_level_order(values):
    """根据层序遍历序列构建完全二叉树"""
    if not values or values[0] == "null":
        return None
    
    nodes = []
    for val in values:
        if val != "null":
            nodes.append(TreeNode(int(val)))
        else:
            nodes.append(None)
    
    for i in range(len(nodes)):
        if nodes[i] is not None:
            left_idx = 2 * i + 1
            right_idx = 2 * i + 2
            
            if left_idx < len(nodes):
                nodes[i].left = nodes[left_idx]
            if right_idx < len(nodes):
                nodes[i].right = nodes[right_idx]
    
    return nodes[0] if nodes else None

def generate_complete_tree(max_nodes=100):
    """生成完全二叉树的层序遍历序列"""
    if max_nodes == 0:
        return []
    
    n = random.randint(1, max_nodes)
    values = [str(random.randint(1, 100)) for _ in range(n)]
    return values

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            values = ["1", "2", "3", "4", "5", "6"]
        elif i == 2:
            # 样例2
            values = [str(x) for x in range(1, 16)]
        elif i == 3:
            # 样例3
            values = ["1"]
        else:
            # 随机生成
            values = generate_complete_tree(200)
        
        root = build_complete_tree_from_level_order(values)
        result = solve(root)
        
        in_data = f"{len(values)}\n"
        in_data += " ".join(values) + "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
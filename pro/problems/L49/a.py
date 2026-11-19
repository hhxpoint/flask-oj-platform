import zipfile, random, os

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(root, targetSum):
    """路径总和 - 递归"""
    if not root:
        return False
    
    # 如果是叶子节点，检查是否等于目标值
    if not root.left and not root.right:
        return root.val == targetSum
    
    # 递归检查左右子树
    remaining = targetSum - root.val
    return solve(root.left, remaining) or solve(root.right, remaining)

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

def find_all_root_to_leaf_paths(root):
    """找到所有根到叶子的路径和"""
    if not root:
        return []
    
    paths = []
    
    def dfs(node, current_sum):
        if not node:
            return
        
        current_sum += node.val
        
        if not node.left and not node.right:
            paths.append(current_sum)
            return
        
        dfs(node.left, current_sum)
        dfs(node.right, current_sum)
    
    dfs(root, 0)
    return paths

def generate_random_tree(max_nodes=15):
    """生成随机二叉树的层序遍历序列"""
    if max_nodes == 0:
        return []
    
    n = random.randint(1, max_nodes)
    values = [str(random.randint(-10, 10))]
    
    for _ in range(n - 1):
        if random.random() < 0.6:  # 60%概率有值
            values.append(str(random.randint(-10, 10)))
        else:
            values.append("null")
    
    return values

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            values = ["5", "4", "8", "11", "null", "13", "4", "7", "2", "null", "null", "null", "1"]
            targetSum = 22
        elif i == 2:
            # 样例2
            values = ["1", "2"]
            targetSum = 5
        elif i == 3:
            # 样例3
            values = ["-2", "null", "-3"]
            targetSum = -5
        else:
            # 随机生成
            values = generate_random_tree(20)
            root = build_tree_from_level_order(values)
            all_sums = find_all_root_to_leaf_paths(root)
            
            if all_sums and random.random() < 0.5:  # 50%使用存在的路径和
                targetSum = random.choice(all_sums)
            else:
                targetSum = random.randint(-50, 50)
        
        root = build_tree_from_level_order(values)
        result = solve(root, targetSum)
        
        in_data = f"{len(values)} {targetSum}\n"
        if values:
            in_data += " ".join(values) + "\n"
        else:
            in_data += "\n"
        
        out_data = "true\n" if result else "false\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
import zipfile, random, os
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(nums):
    """将有序数组转换为二叉搜索树"""
    if not nums:
        return None
    
    def build_tree(left, right):
        if left > right:
            return None
        
        mid = (left + right) // 2
        root = TreeNode(nums[mid])
        root.left = build_tree(left, mid - 1)
        root.right = build_tree(mid + 1, right)
        return root
    
    return build_tree(0, len(nums) - 1)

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

def generate_sorted_array(n):
    """生成升序数组"""
    if n == 0:
        return []
    values = []
    current = random.randint(-100, 50)
    for _ in range(n):
        values.append(current)
        current += random.randint(1, 5)
    return values

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            nums = [-10, -3, 0, 5, 9]
        elif i == 2:
            # 样例2
            nums = [1, 2, 3, 4, 5, 6, 7]
        elif i == 3:
            # 样例3
            nums = [0]
        else:
            # 随机生成
            n = random.randint(1, 20)
            nums = generate_sorted_array(n)
        
        root = solve(nums)
        result_values = tree_to_level_order(root)
        
        in_data = f"{len(nums)}\n"
        in_data += " ".join(map(str, nums)) + "\n"
        
        if result_values:
            out_data = " ".join(result_values) + "\n"
        else:
            out_data = "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
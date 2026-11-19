import zipfile, random, os

class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random

def solve(head):
    """随机链表的复制 - 三次遍历法"""
    if not head:
        return None
    
    # 第一次遍历：在每个原节点后面插入复制节点
    current = head
    while current:
        new_node = Node(current.val)
        new_node.next = current.next
        current.next = new_node
        current = new_node.next
    
    # 第二次遍历：设置复制节点的random指针
    current = head
    while current:
        if current.random:
            current.next.random = current.random.next
        current = current.next.next
    
    # 第三次遍历：分离原链表和复制链表
    old_head = head
    new_head = head.next
    current_old = old_head
    current_new = new_head
    
    while current_old:
        current_old.next = current_old.next.next
        current_new.next = current_new.next.next if current_new.next else None
        current_old = current_old.next
        current_new = current_new.next
    
    return new_head

def create_random_linked_list(node_data):
    """根据节点数据创建带随机指针的链表"""
    if not node_data:
        return None
    
    # 创建所有节点
    nodes = [Node(val) for val, _ in node_data]
    
    # 设置next指针
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    
    # 设置random指针
    for i, (_, random_idx) in enumerate(node_data):
        if random_idx >= 0:
            nodes[i].random = nodes[random_idx]
    
    return nodes[0] if nodes else None

def linked_list_to_data(head):
    """将带随机指针的链表转换为数据格式"""
    if not head:
        return []
    
    # 先收集所有节点并建立索引映射
    nodes = []
    current = head
    while current:
        nodes.append(current)
        current = current.next
    
    node_to_index = {node: i for i, node in enumerate(nodes)}
    
    # 转换为输出格式
    result = []
    for node in nodes:
        val = node.val
        random_idx = node_to_index.get(node.random, -1)
        result.append((val, random_idx))
    
    return result

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            node_data = [(7, -1), (13, 0), (11, 4), (10, 2), (1, 0)]
        elif i == 2:
            # 样例2
            node_data = [(1, -1)]
        elif i == 3:
            # 样例3
            node_data = []
        else:
            # 随机生成
            n = random.randint(0, 10)
            if n == 0:
                node_data = []
            else:
                values = [random.randint(-100, 100) for _ in range(n)]
                random_indices = []
                for j in range(n):
                    if random.random() < 0.3:  # 30%概率为null
                        random_indices.append(-1)
                    else:
                        random_indices.append(random.randint(0, n - 1))
                node_data = list(zip(values, random_indices))
        
        head = create_random_linked_list(node_data)
        copied_head = solve(head)
        result_data = linked_list_to_data(copied_head)
        
        in_data = f"{len(node_data)}\n"
        for val, rand_idx in node_data:
            in_data += f"{val} {rand_idx}\n"
        
        out_data = ""
        for val, rand_idx in result_data:
            out_data += f"{val} {rand_idx}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
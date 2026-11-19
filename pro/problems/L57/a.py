import zipfile, random, os

class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

def solve(node):
    """克隆图 - DFS"""
    if not node:
        return None
    
    visited = {}
    
    def dfs(original):
        if original in visited:
            return visited[original]
        
        clone = Node(original.val)
        visited[original] = clone
        
        for neighbor in original.neighbors:
            clone.neighbors.append(dfs(neighbor))
        
        return clone
    
    return dfs(node)

def build_graph_from_input(node_data):
    """根据输入数据构建图"""
    if not node_data:
        return None
    
    nodes = {}
    # 创建所有节点
    for i, (val, _) in enumerate(node_data):
        node_id = i + 1
        nodes[node_id] = Node(val)
    
    # 连接邻居
    for i, (_, neighbors) in enumerate(node_data):
        node_id = i + 1
        for neighbor_id in neighbors:
            nodes[node_id].neighbors.append(nodes[neighbor_id])
    
    return nodes[1] if nodes else None

def graph_to_output_format(node):
    """将图转换为输出格式"""
    if not node:
        return []
    
    visited = set()
    result = {}
    
    def dfs(n):
        if n.val in visited:
            return
        visited.add(n.val)
        result[n.val] = [neighbor.val for neighbor in n.neighbors]
        for neighbor in n.neighbors:
            dfs(neighbor)
    
    dfs(node)
    
    # 按节点值排序输出
    sorted_result = []
    for val in sorted(result.keys()):
        neighbors = sorted(result[val])
        sorted_result.append([val] + neighbors)
    
    return sorted_result

def generate_random_graph(max_nodes=10):
    """生成随机连通图"""
    if max_nodes == 0:
        return []
    
    n = random.randint(1, max_nodes)
    # 生成节点值（确保唯一）
    values = list(range(1, n + 1))
    random.shuffle(values)
    
    node_data = []
    for i in range(n):
        node_val = values[i]
        # 随机选择邻居（至少保证连通性）
        if i == 0:
            # 第一个节点连接到第二个（如果存在）
            neighbors = [2] if n > 1 else []
        else:
            # 其他节点至少连接到前一个节点
            neighbors = [i]
            # 随机添加其他邻居
            for j in range(1, n + 1):
                if j != i + 1 and random.random() < 0.3:
                    neighbors.append(j)
        
        neighbors = sorted(list(set(neighbors)))
        node_data.append((node_val, neighbors))
    
    return node_data

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            node_data = [(1, [2, 4]), (2, [1, 3]), (3, [2, 4]), (4, [1, 3])]
        elif i == 2:
            # 样例2
            node_data = [(1, [])]
        elif i == 3:
            # 样例3
            node_data = [(1, [2, 3]), (2, [1, 3]), (3, [1, 2])]
        else:
            # 随机生成
            node_data = generate_random_graph(8)
        
        original_graph = build_graph_from_input(node_data)
        cloned_graph = solve(original_graph)
        output_data = graph_to_output_format(cloned_graph)
        
        in_data = f"{len(node_data)}\n"
        for val, neighbors in node_data:
            if neighbors:
                in_data += f"{val} " + " ".join(map(str, neighbors)) + "\n"
            else:
                in_data += f"{val}\n"
        
        out_data = ""
        for row in output_data:
            out_data += " ".join(map(str, row)) + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
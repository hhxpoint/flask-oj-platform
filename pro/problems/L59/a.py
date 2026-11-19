import zipfile, random, os
from collections import deque

def solve(numCourses, prerequisites):
    """课程表 II - 拓扑排序"""
    # 构建邻接表和入度数组
    graph = [[] for _ in range(numCourses)]
    indegree = [0] * numCourses
    
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        indegree[course] += 1
    
    # 找到所有入度为0的节点
    queue = deque()
    for i in range(numCourses):
        if indegree[i] == 0:
            queue.append(i)
    
    result = []
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    
    return result if len(result) == numCourses else []

def generate_valid_prerequisites(numCourses, max_edges=10):
    """生成有效的先修课程关系（无环）"""
    prerequisites = []
    available_courses = list(range(numCourses))
    
    # 随机生成拓扑顺序
    topo_order = available_courses[:]
    random.shuffle(topo_order)
    
    # 在拓扑顺序中添加边（只能从前指向后）
    for _ in range(random.randint(0, min(max_edges, numCourses * (numCourses - 1) // 2))):
        i = random.randint(0, len(topo_order) - 2)
        j = random.randint(i + 1, len(topo_order) - 1)
        prerequisites.append([topo_order[j], topo_order[i]])
    
    return prerequisites

def generate_cyclic_prerequisites(numCourses, max_edges=10):
    """生成包含环的先修课程关系"""
    prerequisites = generate_valid_prerequisites(numCourses, max_edges)
    if numCourses >= 2 and len(prerequisites) > 0:
        # 添加一个反向边来创建环
        last_course = prerequisites[-1][0]
        first_course = prerequisites[0][1]
        prerequisites.append([first_course, last_course])
    
    return prerequisites

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            numCourses = 2
            prerequisites = [[1, 0]]
        elif i == 2:
            # 样例2
            numCourses = 4
            prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
        elif i == 3:
            # 样例3
            numCourses = 2
            prerequisites = [[1, 0], [0, 1]]
        else:
            # 随机生成
            numCourses = random.randint(1, 10)
            if random.random() < 0.5:  # 50%有效
                prerequisites = generate_valid_prerequisites(numCourses, 15)
            else:
                prerequisites = generate_cyclic_prerequisites(numCourses, 15)
        
        result = solve(numCourses, prerequisites)
        
        in_data = f"{numCourses} {len(prerequisites)}\n"
        for a, b in prerequisites:
            in_data += f"{a} {b}\n"
        
        if result:
            out_data = " ".join(map(str, result)) + "\n"
        else:
            out_data = "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
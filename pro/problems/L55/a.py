import zipfile, random, os

def solve(grid):
    """岛屿的最大面积 - DFS"""
    if not grid or not grid[0]:
        return 0
    
    m, n = len(grid), len(grid[0])
    max_area = 0
    
    def dfs(i, j):
        if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] == '0':
            return 0
        grid[i][j] = '0'  # 标记为已访问
        area = 1
        area += dfs(i + 1, j)
        area += dfs(i - 1, j)
        area += dfs(i, j + 1)
        area += dfs(i, j - 1)
        return area
    
    for i in range(m):
        for j in range(n):
            if grid[i][j] == '1':
                area = dfs(i, j)
                max_area = max(max_area, area)
    
    return max_area

def generate_random_grid(max_m=10, max_n=10):
    """生成随机网格"""
    m = random.randint(1, max_m)
    n = random.randint(1, max_n)
    grid = []
    for _ in range(m):
        row = ''.join(random.choice(['0', '1']) for _ in range(n))
        grid.append(row)
    return grid

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            grid = ["11000", "11000", "00011", "00011"]
        elif i == 2:
            # 样例2
            grid = ["0"]
        elif i == 3:
            # 样例3
            grid = ["11111", "10001", "10101", "10001", "11111"]
        else:
            # 随机生成
            grid = generate_random_grid(12, 12)
        
        # 创建可修改的副本
        grid_copy = [list(row) for row in grid]
        result = solve(grid_copy)
        
        in_data = f"{len(grid)} {len(grid[0])}\n"
        for row in grid:
            in_data += row + "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
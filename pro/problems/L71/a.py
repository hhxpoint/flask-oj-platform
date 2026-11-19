import zipfile, random, os

def solve(matrix):
    """最大正方形 - 动态规划"""
    if not matrix or not matrix[0]:
        return 0
    
    m, n = len(matrix), len(matrix[0])
    dp = [[0] * n for _ in range(m)]
    max_side = 0
    
    # 初始化第一行和第一列
    for i in range(m):
        if matrix[i][0] == '1':
            dp[i][0] = 1
            max_side = 1
    
    for j in range(n):
        if matrix[0][j] == '1':
            dp[0][j] = 1
            max_side = 1
    
    # 填充dp表
    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][j] == '1':
                dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1
                max_side = max(max_side, dp[i][j])
    
    return max_side * max_side

def generate_random_matrix(max_m=20, max_n=20):
    """生成随机矩阵"""
    m = random.randint(1, max_m)
    n = random.randint(1, max_n)
    matrix = []
    for _ in range(m):
        row = ''.join(random.choice(['0', '1']) for _ in range(n))
        matrix.append(row)
    return matrix

def generate_matrix_with_square(max_m=20, max_n=20):
    """生成包含正方形的矩阵"""
    m = random.randint(2, max_m)
    n = random.randint(2, max_n)
    matrix = [['0' for _ in range(n)] for _ in range(m)]
    
    # 随机放置一个正方形
    side = random.randint(1, min(m, n))
    start_i = random.randint(0, m - side)
    start_j = random.randint(0, n - side)
    
    for i in range(start_i, start_i + side):
        for j in range(start_j, start_j + side):
            matrix[i][j] = '1'
    
    # 随机添加其他1
    for i in range(m):
        for j in range(n):
            if matrix[i][j] == '0' and random.random() < 0.3:
                matrix[i][j] = '1'
    
    return [''.join(row) for row in matrix]

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            matrix = ["10100", "10111", "11111", "10010"]
        elif i == 2:
            # 样例2
            matrix = ["01", "10"]
        elif i == 3:
            # 样例3
            matrix = ["0"]
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%包含正方形
                matrix = generate_matrix_with_square(50, 50)
            else:
                matrix = generate_random_matrix(50, 50)
        
        result = solve(matrix)
        
        in_data = f"{len(matrix)} {len(matrix[0])}\n"
        for row in matrix:
            in_data += row + "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
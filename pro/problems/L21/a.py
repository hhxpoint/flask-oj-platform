import zipfile, random, os

def solve(matrix, target):
    """搜索二维矩阵 II - 从右上角开始搜索"""
    if not matrix or not matrix[0]:
        return False
    
    m, n = len(matrix), len(matrix[0])
    row, col = 0, n - 1
    
    while row < m and col >= 0:
        if matrix[row][col] == target:
            return True
        elif matrix[row][col] > target:
            col -= 1
        else:
            row += 1
    
    return False

def generate_sorted_matrix(m, n):
    """生成行列都升序的矩阵"""
    matrix = [[0] * n for _ in range(m)]
    
    # 从左上角开始填充，确保行列都升序
    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0:
                matrix[i][j] = random.randint(-1000, 1000)
            elif i == 0:
                matrix[i][j] = matrix[i][j-1] + random.randint(0, 10)
            elif j == 0:
                matrix[i][j] = matrix[i-1][j] + random.randint(0, 10)
            else:
                # 取上方和左方的最大值，再加一个随机数
                matrix[i][j] = max(matrix[i-1][j], matrix[i][j-1]) + random.randint(0, 10)
    
    return matrix

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            matrix = [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16]]
            target = 5
        elif i == 2:
            # 样例2
            matrix = [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16]]
            target = 13
        elif i == 3:
            # 样例3
            matrix = [[1]]
            target = 0
        else:
            # 随机生成
            m = random.randint(1, 20)
            n = random.randint(1, 20)
            matrix = generate_sorted_matrix(m, n)
            # 随机选择target：50%在矩阵中，50%不在
            if random.random() < 0.5:
                # 在矩阵中选择一个元素
                target = matrix[random.randint(0, m-1)][random.randint(0, n-1)]
            else:
                # 选择一个不在矩阵中的值
                target = random.randint(-2000, 2000)
        
        in_data = f"{len(matrix)} {len(matrix[0])} {target}\n"
        for row in matrix:
            in_data += " ".join(map(str, row)) + "\n"
        
        result = solve(matrix, target)
        out_data = "true\n" if result else "false\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
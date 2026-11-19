import zipfile, random, os

def solve(matrix):
    """矩阵置零 - 原地算法"""
    if not matrix or not matrix[0]:
        return matrix
    
    m, n = len(matrix), len(matrix[0])
    first_row_has_zero = False
    first_col_has_zero = False
    
    # 检查第一行是否有0
    for j in range(n):
        if matrix[0][j] == 0:
            first_row_has_zero = True
            break
    
    # 检查第一列是否有0
    for i in range(m):
        if matrix[i][0] == 0:
            first_col_has_zero = True
            break
    
    # 使用第一行和第一列作为标记
    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][j] == 0:
                matrix[i][0] = 0
                matrix[0][j] = 0
    
    # 根据标记置零
    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0
    
    # 处理第一行
    if first_row_has_zero:
        for j in range(n):
            matrix[0][j] = 0
    
    # 处理第一列
    if first_col_has_zero:
        for i in range(m):
            matrix[i][0] = 0
    
    return matrix

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            matrix = [[1, 1, 1, 1], [1, 0, 1, 1], [1, 1, 1, 1]]
        elif i == 2:
            # 样例2
            matrix = [[0, 1], [1, 1]]
        elif i == 3:
            # 样例3
            matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        else:
            # 随机生成
            m = random.randint(1, 20)
            n = random.randint(1, 20)
            matrix = []
            for _ in range(m):
                row = []
                for _ in range(n):
                    if random.random() < 0.1:  # 10%概率为0
                        row.append(0)
                    else:
                        row.append(random.randint(-100, 100))
                matrix.append(row)
        
        original_matrix = [row[:] for row in matrix]  # 深拷贝用于输入
        
        result = solve(matrix)
        
        in_data = f"{len(original_matrix)} {len(original_matrix[0])}\n"
        for row in original_matrix:
            in_data += " ".join(map(str, row)) + "\n"
        
        out_data = ""
        for row in result:
            out_data += " ".join(map(str, row)) + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
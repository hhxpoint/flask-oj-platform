import zipfile, random, os

def solve(matrix):
    """旋转图像 - 原地旋转"""
    if not matrix or not matrix[0]:
        return matrix
    
    n = len(matrix)
    
    # 转置矩阵
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    
    # 水平翻转每一行
    for i in range(n):
        for j in range(n // 2):
            matrix[i][j], matrix[i][n - 1 - j] = matrix[i][n - 1 - j], matrix[i][j]
    
    return matrix

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        elif i == 2:
            # 样例2
            matrix = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
        elif i == 3:
            # 样例3
            matrix = [[1]]
        else:
            # 随机生成
            n = random.randint(1, 20)
            matrix = []
            for _ in range(n):
                row = []
                for _ in range(n):
                    row.append(random.randint(-1000, 1000))
                matrix.append(row)
        
        original_matrix = [row[:] for row in matrix]  # 深拷贝用于输入
        
        result = solve(matrix)
        
        in_data = f"{len(original_matrix)}\n"
        for row in original_matrix:
            in_data += " ".join(map(str, row)) + "\n"
        
        out_data = ""
        for row in result:
            out_data += " ".join(map(str, row)) + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
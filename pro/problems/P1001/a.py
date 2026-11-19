# 这是一个运行在你本地电脑上的数据生成脚本范例 (不用放进 pro 文件夹)
import zipfile
import random

with zipfile.ZipFile('data.zip', 'w') as zf:
    for i in range(1, 1001):  # 生成 1000 个测试点
        a = random.randint(1, 10000)
        b = random.randint(1, 10000)
        
        in_data = f"{a} {b}\n"
        out_data = f"{a + b}\n"
        
        # 直接把字符串写进 zip 里的虚拟文件中！连真的文件都不用建！
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print("data.zip 生成完毕！")
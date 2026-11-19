import zipfile, random, os

class WordDictionary:
    def __init__(self):
        self.words = set()
    
    def addWord(self, word):
        self.words.add(word)
    
    def search(self, word):
        if '.' not in word:
            return word in self.words
        
        # 处理包含 '.' 的情况
        for w in self.words:
            if len(w) != len(word):
                continue
            
            match = True
            for i in range(len(word)):
                if word[i] != '.' and word[i] != w[i]:
                    match = False
                    break
            
            if match:
                return True
        
        return False

def generate_random_word(max_length=10, include_dot=False):
    """生成随机单词"""
    length = random.randint(1, max_length)
    chars = 'abcdefghijklmnopqrstuvwxyz'
    if include_dot:
        chars += '.'
    return ''.join(random.choice(chars) for _ in range(length))

def generate_operations(num_ops=20):
    """生成随机操作序列"""
    operations = []
    added_words = set()
    
    for _ in range(num_ops):
        if len(added_words) == 0 or random.random() < 0.6:  # 60%添加
            word = generate_random_word(8, False)
            operations.append((0, word))
            added_words.add(word)
        else:  # 40%搜索
            if added_words and random.random() < 0.7:
                # 70%基于已添加的单词生成搜索词
                base_word = random.choice(list(added_words))
                search_word = list(base_word)
                # 随机替换一些字符为'.'
                for i in range(len(search_word)):
                    if random.random() < 0.3:
                        search_word[i] = '.'
                search_word = ''.join(search_word)
            else:
                # 30%完全随机
                search_word = generate_random_word(8, True)
            operations.append((1, search_word))
    
    return operations

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            operations = [(0, "bad"), (0, "dad"), (0, "mad"), 
                         (1, "pad"), (1, "bad"), (1, ".ad")]
        elif i == 2:
            # 样例2
            operations = [(0, "a"), (0, "a"), (1, "."), (1, "a"), 
                         (1, "aa"), (1, ".a"), (1, "a."), (0, "ab")]
        else:
            # 随机生成
            operations = generate_operations(15)
        
        word_dict = WordDictionary()
        output_lines = []
        
        for op_type, word in operations:
            if op_type == 0:  # addWord
                word_dict.addWord(word)
            else:  # search
                result = word_dict.search(word)
                output_lines.append("true" if result else "false")
        
        in_data = f"{len(operations)}\n"
        for op_type, word in operations:
            in_data += f"{op_type} {word}\n"
        
        out_data = "\n".join(output_lines)
        if output_lines:
            out_data += "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
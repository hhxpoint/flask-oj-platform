import zipfile, random, os

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
    
    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end
    
    def startsWith(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

def generate_random_word(max_length=10):
    """生成随机单词"""
    length = random.randint(1, max_length)
    return ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(length))

def generate_operations(num_ops=20):
    """生成随机操作序列"""
    operations = []
    inserted_words = set()
    
    for _ in range(num_ops):
        op_type = random.randint(0, 2)
        if op_type == 0:  # insert
            word = generate_random_word()
            operations.append((0, word))
            inserted_words.add(word)
        elif op_type == 1:  # search
            if inserted_words and random.random() < 0.7:
                word = random.choice(list(inserted_words))
            else:
                word = generate_random_word()
            operations.append((1, word))
        else:  # startsWith
            if inserted_words and random.random() < 0.7:
                word = random.choice(list(inserted_words))
                # 取前缀
                prefix_len = random.randint(1, len(word))
                prefix = word[:prefix_len]
            else:
                prefix = generate_random_word()
            operations.append((2, prefix))
    
    return operations

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            operations = [(0, "apple"), (1, "apple"), (1, "app"), (2, "app"), 
                         (0, "app"), (1, "app"), (2, "app"), (1, "ap")]
        elif i == 2:
            # 样例2
            operations = [(0, "a"), (1, "a"), (2, "a"), (1, "b"), (2, "b")]
        else:
            # 随机生成
            operations = generate_operations(15)
        
        trie = Trie()
        output_lines = []
        
        for op_type, word in operations:
            if op_type == 0:  # insert
                trie.insert(word)
            elif op_type == 1:  # search
                result = trie.search(word)
                output_lines.append("true" if result else "false")
            else:  # startsWith
                result = trie.startsWith(word)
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
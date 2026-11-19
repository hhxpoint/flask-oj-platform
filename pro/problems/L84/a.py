import zipfile, random, os

def solve(s, wordDict):
    """单词拆分 II - 回溯 + 记忆化"""
    word_set = set(wordDict)
    memo = {}
    
    def backtrack(start):
        if start in memo:
            return memo[start]
        
        if start == len(s):
            return [""]
        
        result = []
        for end in range(start + 1, len(s) + 1):
            word = s[start:end]
            if word in word_set:
                sentences = backtrack(end)
                for sentence in sentences:
                    if sentence:
                        result.append(word + " " + sentence)
                    else:
                        result.append(word)
        
        memo[start] = result
        return result
    
    return backtrack(0)

def generate_valid_case():
    """生成有效的测试用例"""
    words = ["cat", "cats", "and", "sand", "dog", "pine", "apple", "pen", "applepen", "pineapple"]
    selected_words = random.sample(words, random.randint(3, min(6, len(words))))
    
    # 构建目标字符串
    target_parts = []
    for _ in range(random.randint(2, 4)):
        target_parts.append(random.choice(selected_words))
    
    target = ''.join(target_parts)
    return target, selected_words

def generate_random_case():
    """生成随机测试用例"""
    target = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(random.randint(5, 15)))
    word_count = random.randint(2, 6)
    words = []
    for _ in range(word_count):
        word_len = random.randint(1, min(5, len(target)))
        word = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(word_len))
        words.append(word)
    
    return target, words

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            s = "catsanddog"
            wordDict = ["cat", "cats", "and", "sand", "dog"]
        elif i == 2:
            # 样例2
            s = "pineapplepenapple"
            wordDict = ["apple", "pen", "applepen", "pine", "pineapple"]
        elif i == 3:
            # 样例3
            s = "catsandog"
            wordDict = ["cats", "dog"]
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%有效
                s, wordDict = generate_valid_case()
            else:
                s, wordDict = generate_random_case()
        
        result = solve(s, wordDict)
        result.sort()  # 排序以确保输出一致性
        
        in_data = f"{s}\n{len(wordDict)}\n"
        for word in wordDict:
            in_data += word + "\n"
        
        out_data = ""
        for sentence in result:
            out_data += sentence + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
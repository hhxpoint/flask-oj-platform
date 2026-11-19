import zipfile, random, os

def solve(s, wordDict):
    """单词拆分 - 动态规划"""
    word_set = set(wordDict)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True
    
    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    
    return dp[n]

def generate_valid_case(max_word_count=10):
    """生成有效的测试用例"""
    words = ["a", "aa", "aaa", "ab", "ba", "abc", "bca", "cab", "hello", "world", "leet", "code", "apple", "pen"]
    selected_words = random.sample(words, random.randint(2, min(5, len(words))))
    
    # 构建目标字符串
    target_parts = []
    for _ in range(random.randint(2, 6)):
        target_parts.append(random.choice(selected_words))
    
    target = ''.join(target_parts)
    return target, selected_words

def generate_random_case(max_word_count=10):
    """生成随机测试用例"""
    target = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(random.randint(5, 20)))
    word_count = random.randint(2, max_word_count)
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
            s = "leetcode"
            wordDict = ["leet", "code"]
        elif i == 2:
            # 样例2
            s = "applepenapple"
            wordDict = ["apple", "pen"]
        elif i == 3:
            # 样例3
            s = "catsandog"
            wordDict = ["cats", "dog", "sand", "and", "cat"]
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%有效
                s, wordDict = generate_valid_case(8)
            else:
                s, wordDict = generate_random_case(8)
        
        result = solve(s, wordDict)
        
        in_data = f"{s}\n{len(wordDict)}\n"
        for word in wordDict:
            in_data += word + "\n"
        
        out_data = "true\n" if result else "false\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")
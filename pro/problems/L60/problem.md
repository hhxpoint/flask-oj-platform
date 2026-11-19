### 题目描述
Trie（发音类似 "try"）或者说前缀树是一种树形数据结构，用于高效地存储和检索字符串数据集中的键。这一数据结构有相当多的应用情景，例如自动补全和拼写检查。

请你实现 Trie 类：
- `Trie()` 初始化前缀树对象。
- `void insert(String word)` 向前缀树中插入字符串 `word` 。
- `boolean search(String word)` 如果字符串 `word` 在前缀树中，返回 `true`（即，在检索之前已经插入）；否则，返回 `false` 。
- `boolean startsWith(String prefix)` 如果之前已经插入的字符串 `word` 的前缀之一为 `prefix` ，返回 `true` ；否则，返回 `false` 。

### 输入格式
第一行一个整数 $q$ $(1 \le q \le 3 \times 10^4)$。
接下来 $q$ 行，每行描述一个操作：
- `0 word` 表示调用 `insert(word)`
- `1 word` 表示调用 `search(word)`
- `2 prefix` 表示调用 `startsWith(prefix)`

其中 $1 \le |word|, |prefix| \le 2000$，只包含小写英文字母。

### 输出格式
对于每个 `search` 操作，输出一行 "true" 或 "false"；
对于每个 `startsWith` 操作，输出一行 "true" 或 "false"；
`insert` 操作不输出任何内容。

### 样例
**输入**：
```
8
0 apple
1 apple
1 app
2 app
0 app
1 app
2 app
1 ap
```

**输出**：
```
true
false
true
true
true
false
```

**输入**：
```
5
0 a
1 a
2 a
1 b
2 b
```

**输出**：
```
true
true
false
false
```
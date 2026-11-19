### 题目描述
请你设计一个数据结构，支持以下两种操作：
- `void addWord(word)` 将 `word` 添加到数据结构中。
- `bool search(word)` 如果数据结构中存在字符串与 `word` 匹配，则返回 `true` ；否则，返回 `false` 。`word` 中可能包含一些 '.' ，每个 '.' 都可以表示任何一个字母。

### 输入格式
第一行一个整数 $q$ $(1 \le q \le 10^4)$。
接下来 $q$ 行，每行描述一个操作：
- `0 word` 表示调用 `addWord(word)`
- `1 word` 表示调用 `search(word)`

其中 $1 \le |word| \le 25$，只包含小写英文字母和 '.' 字符。

### 输出格式
对于每个 `search` 操作，输出一行 "true" 或 "false"；
`addWord` 操作不输出任何内容。

### 样例
**输入**：
```
6
0 bad
0 dad
0 mad
1 pad
1 bad
1 .ad
```

**输出**：
```
false
true
true
```

**输入**：
```
8
0 a
0 a
1 .
1 a
1 aa
1 .a
1 a.
0 ab
```

**输出**：
```
true
true
false
false
false
```
### 题目描述
给定一个字符串 `s` 和一个字符串字典 `wordDict` ，在字符串中增加空格来构建一个句子，使得句子中所有的单词都在词典中。以任意顺序返回所有这些可能的句子。

注意：词典中的同一个单词可能在分段中被重复使用多次。

### 输入格式
第一行一个字符串 $s$ $(1 \le |s| \le 20)$。
第二行一个整数 $n$ $(1 \le n \le 100)$。
接下来 $n$ 行，每行一个字符串 $word_i$ $(1 \le |word_i| \le 10)$。

所有字符串只包含小写英文字母。

### 输出格式
输出若干行，每行一个可能的句子（单词间用空格分隔）。
如果无解，输出空行。
结果可以按任意顺序输出。

### 样例
**输入**：
```
catsanddog
3
cat
cats
and
sand
dog
```

**输出**：
```
cat sand dog
cats and dog
```

**输入**：
``>
pineapplepenapple
4
apple
pen
applepen
pine
pineapple
```

**输出**：
```
pine apple pen apple
pine applepen apple
pineapple pen apple
```

**输入**：
``>
catsandog
2
cats
dog
```

**输出**：
```

```
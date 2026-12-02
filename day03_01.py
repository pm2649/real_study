def count_chars(s):
    d = {}
    for ch in s:
        if ch in d:
            d[ch] += 1
        else:
            d[ch] = 1
    return d
print(count_chars("hello"))
# 第二次提交前改的
def count_chars(s):
    d = {}
    for char in s:
        if char in d:
            d[char]+=1
        else:
            d[char] = 1
    return d
print(count_chars("anagram"))
def is_anagram(s, t):
    return count_chars(s) == count_chars(t)
print(is_anagram("anagram", "nagaram"))   # True
print(is_anagram("rat", "car"))           # False
print(is_anagram("ab", "ba"))               # True

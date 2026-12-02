def count_chars(s):
    d = {}
    for ch in s:
        if ch in d:
            d[ch] += 1
        else:
            d[ch] = 1
    return d
def first_uniq_char(s):
    d = count_chars(s)
    for ch in s:
        if d[ch] == 1:          # 空 1：出现几次才算“唯一”？
            return ch   # 空 2：返回什么？
    return ''
print(first_uniq_char("abacabad"))   # c
print(first_uniq_char("aabb"))       # 空行
def majority(nums):
    d = count_chars(nums)     # 传列表也行，键是数字
    for num, c in d.items():
        if c > len(nums) // 2:              # 空 1：c 要比什么大，才算“超过一半”？
            return num       # 空 2
print(majority([3, 2, 3]))                  # 3
print(majority([2, 2, 1, 1, 1, 2, 2]))      # 2
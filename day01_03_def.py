# 1. add(a, b) 返回 a + b
def add(a, b):
    return a + b

# 2. is_pass(score) 返回 True / False（>= 60 为 True）
def is_pass(score):
    if score >= 60:
        return True
    else:
        return False
# 3. max3(a, b, c) 返回三个数里最大的（可以用 if，也可以用 max()）
def max3(a, b, c):
    return max(a, b, c)
# 4. count_pass(scores) 传入一个列表，返回 >= 60 的个数（要用 for）
def count_pass(scores):
    count = 0
    for score in scores:
        if score >= 60:
            count += 1
    return count
# 5. greet(name) 打印「你好，XXX」（这题用 print，不用 return）
def greet(name):
    print("你好，" + name)
print(add(3, 5))                    # 8
print(is_pass(72), is_pass(50))     # True False
print(max3(3, 9, 5))                # 9
print(count_pass([72, 45, 88, 60])) # 3
greet("彭铭")                        # 你好，彭铭
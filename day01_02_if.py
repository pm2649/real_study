# 1) 定义一个分数
score = 72

# 2) 用 if / elif / else 判断：
#    >= 90 打印「优秀」，>= 60 打印「及格」，否则打印「不及格」
if score >= 90:
    print("优秀")
elif score >= 60:
    print("及格")
else:
    print("不及格")
# 3) 定义一个列表，装 3 个你喜欢的东西
items = ["a", "b", "c"]

# 4) 用 for 循环逐个打印「我喜欢 XXX」
for i in items:
    print("我喜欢", i)
for o in range(len(items)):
    print("我喜欢", items[o])

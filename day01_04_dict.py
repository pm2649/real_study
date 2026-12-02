# 1) 建字典，3 个键值（科目: 分数）
scores = {"语文": 88, "数学": 95, "英语": 76}

# 2) 打印「数学」的分数
print(scores["数学"])
# 3) 用 get 查「物理」，没有就给 0
print(scores.get("物理", 0))
scores["物理"] = 90
# 4) 新增「物理」= 90
print(scores)
for subject in scores:
    print(subject, scores[subject])

# 5) 用 items() 遍历，打印每个键和值
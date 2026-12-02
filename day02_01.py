scores = {"语文":88, "数学":92, "英语":85}
def ave_score(scores):
    return sum(scores.values()) / len(scores)
for i in scores:
    print(i, scores[i])
print("平均分是：", format(ave_score(scores), ".2f"))

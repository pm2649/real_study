path = r"C:\opt\jiangyi_all\④ 基于Milvus库的问答系统__4.1 整体架构与工程流程.txt"

with open(path, "r", encoding="utf-8") as f:
    text = f.read()

print(len(text))
print(text[0:300])
print("-----------")
print(text[300:600])
chunks = []
for start in range(0, len(text), 250):
    chunks.append(text[start:start+300])

print("块数:", len(chunks))
print("第一块:", chunks[0][:40])
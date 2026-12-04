from langchain_community.embeddings import HuggingFaceEmbeddings

PATH = r"C:\opt\jiangyi_all\④ 基于Milvus库的问答系统__4.1 整体架构与工程流程.txt"
MODEL_DIR = r"C:\Users\彭铭\Desktop\RAG\3-文件\rag_qa\models\bge-m3"


def load_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def split_text(text, size=300, overlap=50):
    chunks = []
    for start in range(0, len(text), size - overlap):
        chunks.append(text[start:start + size])
    return chunks


text = load_text(PATH)
chunks = split_text(text)
print("块数:", len(chunks))

emb = HuggingFaceEmbeddings(model_name=MODEL_DIR)
first_vec = emb.embed_query(chunks[0])
print("第一条向量长度:", len(first_vec))

from pymilvus import MilvusClient

client = MilvusClient(uri="http://localhost:19530")
client.using_database("milvus_demo")

rows = []
for i, c in enumerate(chunks):
    rows.append({
        "id": i,
        "vector": emb.embed_query(c),
        "text": c,
        "source": "讲义4.1#块" + str(i),
    })
print("准备插入:", len(rows))

client.insert(collection_name="kb_lecture", data=rows)
client.flush("kb_lecture")

print(client.query(collection_name="kb_lecture", filter="id >= 0",
                   output_fields=["id"], limit=3))
question = "RAG 系统的作者是谁？"

qv = emb.embed_query(question)

hits = client.search(
    collection_name="kb_lecture",
    data=[qv],
    limit=3,
    output_fields=["text", "source"],
)[0]

for h in hits:
    print(round(h["distance"], 3), h["entity"]["source"],
          h["entity"]["text"][:40].replace("\n", " "))
from langchain_ollama import ChatOllama

llm = ChatOllama(model="qwen2.5:7b", temperature=0)

context = "\n\n".join(h["entity"]["text"] for h in hits)

prompt = f"""只能依据下面的资料回答；资料里没有就说“资料中没有提到”。

资料：
{context}

问题：{question}
回答："""

print(llm.invoke(prompt).content)
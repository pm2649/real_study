from langchain_community.embeddings import HuggingFaceEmbeddings

MODEL_DIR = r"C:\Users\彭铭\Desktop\RAG\3-文件\rag_qa\models\bge-m3"

emb = HuggingFaceEmbeddings(model_name=MODEL_DIR)

text = "RAG 是检索增强生成"
vector = emb.embed_query(text)

print("向量长度:", len(vector))
print("前 5 个数:", vector[:5])
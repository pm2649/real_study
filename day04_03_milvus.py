from pymilvus import MilvusClient

client = MilvusClient(uri="http://localhost:19530")
print(client.list_databases())
client.using_database("milvus_demo")

if client.has_collection("kb_lecture"):
    client.drop_collection("kb_lecture")

client.create_collection(
    collection_name="kb_lecture",
    dimension=1024,
    metric_type="COSINE",
)
print("建好了")
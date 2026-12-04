# EduRAG 课程问答 Demo

## 这是什么

## 这是什么

基于 RAG 的课程问答 Demo：把讲义切块、向量化存入 Milvus，
提问时检索最相关的 3 段，拼进 prompt 让大模型基于资料回答；
资料里没有的内容，模型会拒答。

## 怎么跑

1. 启动 Docker（Milvus）
2. 启动 Ollama（qwen2.5:7b）
3. 运行 `python day04_04_insert.py`

## 目录结构

- `day04_01_split.py` —— 读文档 + 切块
- `day04_02_embed.py` —— 文字转向量
- `day04_03_milvus.py` —— 建表
- `day04_04_insert.py` —— 入库 + 检索 + 生成

## 示例

![img.png](img.png)
上图：问「RAG 系统的整体架构」，模型基于检索到的 3 块资料作答。
![img_1.png](img_1.png)
上图：问「作者是谁」，资料里没有，模型回答「资料中没有提到」。
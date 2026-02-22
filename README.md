# Enterprise Hybrid RAG on AWS

Production ready Retrieval Augmented Generation architecture.

Features
- Hybrid search
- Metadata filtering
- Reranking
- Async retrieval
- AWS native architecture

Stack
- S3 document lake
- OpenSearch hybrid index
- Bedrock LLM
- ECS inference service

# How This Architecture Optimises RAG
Hybrid retrieval
Combines:
Semantic search
BM25 keyword search

Metadata filtering
Reduces search space dramatically.

Async retrieval
Parallel queries reduce latency.

Re-ranking
Cross encoder improves accuracy.

User Query
   │
   ▼
Metadata Filter
   │
   ├── Vector Search
   │
   └── Keyword Search
          │
          ▼
      Merge Results
          │
          ▼
       Re-ranker
          │
          ▼
     Context Builder
          │
          ▼
         Bedrock

# Running the System
Start API
uvicorn app.main:app --reload
Query
POST /ask
Example request
{
 "query": "What is the FX settlement policy?",
 "filters": {
   "country": "AU"
 }
}

# Production Deployment on AWS
Typical deployment:
API
│
ECS / EKS
│
├── Retrieval Service
├── Rerank Service
└── LLM Gateway

Storage
│
├── S3 documents
├── OpenSearch hybrid index
└── DynamoDB metadata
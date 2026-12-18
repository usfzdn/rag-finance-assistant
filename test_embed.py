from sentence_transformers import SentenceTransformer

model = SentenceTransformer("intfloat/multilingual-e5-small")


question = "query: What is the minimum liquidity ratio?"
passages = [
    "passage: Le ration de liquidité doit être au moins égal à 100 %.",
    "passage: Banks must hold enough liquid assets for 30 days.",
    "passage: J'ai mangé une pizza hier soir.",
]

q = model.encode(question)
p =model.encode(passages)

print(q.shape)

print(model.similarity(q, p))
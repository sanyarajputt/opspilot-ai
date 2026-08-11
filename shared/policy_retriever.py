import chromadb
from sentence_transformers import SentenceTransformer


POLICY_DIR = "data/policies"
CHROMA_DIR = "outputs/chroma"

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path=CHROMA_DIR)

collection = client.get_or_create_collection(
    name="merchant_policies"
)


def load_policies():
    documents = []
    ids = []

    for filename in [
        "reconciliation_policy.md",
        "refund_policy.md",
        "settlement_policy.md",
        "escalation_policy.md",
    ]:
        path = f"{POLICY_DIR}/{filename}"

        with open(path, "r", encoding="utf-8") as f:
            documents.append(f.read())

        ids.append(filename)

    embeddings = embedding_model.encode(documents).tolist()

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
    )


def retrieve_policy(query: str, top_k: int = 3) -> str:

    query_embedding = embedding_model.encode([query]).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k,
    )

    documents = results.get("documents", [[]])[0]

    return "\n\n---\n\n".join(documents)
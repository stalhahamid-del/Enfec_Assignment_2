from pgvector.django import CosineDistance

from searchapp.models import Document
from searchapp.embeddings import get_embedding


def semantic_search(query, top_k=5):

    query_embedding = get_embedding(query)

    results = (
        Document.objects
        .annotate(distance=CosineDistance("embedding", query_embedding))
        .order_by("distance")[:top_k]
    )

    return [
        {
            "title": doc.title,
            "content": doc.content,
            "score": float(doc.distance)
        }
        for doc in results
    ]
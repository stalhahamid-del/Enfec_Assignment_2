import json
import os

from django.conf import settings

from searchapp.models import Document
from searchapp.embeddings import get_embedding


def load_documents():

    file_path = os.path.join(
        settings.BASE_DIR,
        "searchapp",
        "data",
        "documents.json"
    )

    with open(file_path, "r", encoding="utf-8") as f:
        documents = json.load(f)

    for doc in documents:

        embedding = get_embedding(doc["content"])

        Document.objects.create(
            title=doc["title"],
            content=doc["content"],
            embedding=embedding
        )

    print("Documents loaded successfully")
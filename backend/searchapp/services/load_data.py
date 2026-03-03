import json
import os
from django.conf import settings
from searchapp.models import Document

def load_documents():
    file_path = os.path.join(
        settings.BASE_DIR,
        "searchapp",
        "data",
        "documents.json"
    )

    if not os.path.exists(file_path):
        print("File not found at:", file_path)
        return

    with open(file_path, "r", encoding="utf-8") as f:
        documents = json.load(f)

    for doc in documents:
        Document.objects.get_or_create(
            title=doc["title"],
            content=doc["content"]
        )

    print("✅ Documents loaded successfully!")
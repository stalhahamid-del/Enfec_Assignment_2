from searchapp.models import Document

def keyword_search(query):
    results = Document.objects.filter(content__icontains=query)

    return [
        {
            "title": doc.title,
            "content": doc.content
        }
        for doc in results
    ]


def semantic_search(query):
    # Simple fake semantic logic for now
    results = Document.objects.all()

    return [
        {
            "title": doc.title,
            "content": doc.content,
            "score": 0.9
        }
        for doc in results
        if query.lower() in doc.content.lower()
    ]
from rest_framework.decorators import api_view
from rest_framework.response import Response

from searchapp.semantic_search import semantic_search


@api_view(["GET"])
def search(request):

    query = request.GET.get("query")

    if not query:
        return Response({"error": "Query required"})

    results = semantic_search(query)

    return Response(results)
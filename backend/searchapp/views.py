from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services.search import keyword_search, semantic_search


@api_view(["GET"])
def keyword_search_view(request):
    q = request.GET.get("q", "")
    return Response(keyword_search(q))


@api_view(["GET"])
def semantic_search_view(request):
    q = request.GET.get("q", "")
    return Response(semantic_search(q))
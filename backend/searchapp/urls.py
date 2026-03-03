from django.urls import path
from .views import keyword_search_view, semantic_search_view

urlpatterns = [
    path("keyword-search/", keyword_search_view),
    path("semantic-search/", semantic_search_view),
]
from django.views.generic import ListView
from .models import Article


class ArticlesListView(ListView):
    template_name = "shopapp/article_list.html"
    # model = Article
    context_object_name = "articles"
    queryset = (
        Article.objects
        .select_related("author", "category").defer("author__bio")
        .prefetch_related("tags")
        .defer("content")
    )

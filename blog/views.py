from rest_framework import viewsets
from .models import Article, Kategoriya
from .serializers import ArticleSerializer, KategoriyaSerializer


class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all()

    def get_serializer_class(self):
        return ArticleSerializer


class KategoriyaViewSet(viewsets.ModelViewSet):
    queryset = Kategoriya.objects.all()
    serializer_class = KategoriyaSerializer
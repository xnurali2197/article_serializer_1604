from rest_framework.routers import DefaultRouter
from .views import ArticleViewSet, KategoriyaViewSet

router = DefaultRouter()
router.register('articles', ArticleViewSet)
router.register('categories', KategoriyaViewSet)

urlpatterns = router.urls
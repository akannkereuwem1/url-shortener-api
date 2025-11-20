from rest_framework.routers import DefaultRouter
from .views import URLViewSet

router = DefaultRouter()
router.register(r'shorten', URLViewSet, basename='shorten')

urlpatterns = router.urls
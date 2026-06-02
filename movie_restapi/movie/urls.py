from rest_framework.routers import DefaultRouter
from django.urls import path,include
from .views import GenreViewSet, DirectorViewSet, MovieViewSet, ReviewViewSet

router = DefaultRouter()
router.register(r'genres', GenreViewSet)
router.register(r'directors', DirectorViewSet)
router.register(r'movies', MovieViewSet)
router.register(r'reviews', ReviewViewSet)
urlpatterns = [
    path('', include(router.urls))
]

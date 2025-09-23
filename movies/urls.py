from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MovieAdminViewSet, MovieUserListView, MovieUserDetailView, HallAdminViewSet, SessionAdminViewSet, SessionUserListView, SessionUserDetailView

router = DefaultRouter()
router.register(r'movies/admin', viewset=MovieAdminViewSet, basename='movie')
router.register(r'halls/admin', viewset=HallAdminViewSet, basename='hall')
router.register(r'sessions/admin', viewset=SessionAdminViewSet, basename='session-admin')


urlpatterns = [
    path('', include(router.urls)),
    path('movies/users/', MovieUserListView.as_view(), name = 'movie-user-list'),
    path('movies/users/<int:pk>', MovieUserDetailView.as_view(), name = 'movie-user-detail'),
    path('sessions/user/', SessionUserListView.as_view(), name='session-user-list'),
    path('sessions/user/<int:pk>', SessionUserDetailView.as_view(), name="session-user-detail"),
]
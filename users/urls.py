from django.urls import path
from .views import UserListAPIView, CustomerRetrieveUpdateDestroyAPIView, UserRegisterAPIView
from .views_auth import login_view, logout_view, profile_view, register_view

urlpatterns = [
    path('customers/admin', view=UserListAPIView.as_view(), name="customers-list"),
    path('customers/adminorowner<int:pk>', view=CustomerRetrieveUpdateDestroyAPIView.as_view(), name="customer-detail"),
    path('users/register', view=UserRegisterAPIView.as_view(), name="user-register"),
    path('login/', view=login_view, name="login"),
    path('logout/', view=logout_view, name="logout"),
    path('profile/', view=profile_view, name="profile"),
    path('register/', view=register_view, name="register"),
]
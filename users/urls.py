from django.urls import path
from .views import UserListAPIView, CustomerRetrieveUpdateDestroyAPIView, UserRegisterAPIView

urlpatterns = [
    path('customers/admin', view=UserListAPIView.as_view(), name="customers-list"),
    path('customers/adminorowner<int:pk>', view=CustomerRetrieveUpdateDestroyAPIView.as_view(), name="customer-detail"),
    path('users/register', view=UserRegisterAPIView.as_view(), name="user-register"),
]
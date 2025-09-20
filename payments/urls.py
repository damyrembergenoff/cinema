from django.urls import path
from .views import AdminOrCustomerListAPIView, AdminOrCustomerDetailAPIView, CustomerCreateAPIView

urlpatterns = [
    path('payment/customer', view=CustomerCreateAPIView.as_view(), name="payment-create"),
    path('payments/customeroradmin', view=AdminOrCustomerListAPIView.as_view(), name="payments-list"),
    path('payments/customeroradmin/<int:pk>', view=AdminOrCustomerDetailAPIView.as_view(), name="payment-detail"),
]
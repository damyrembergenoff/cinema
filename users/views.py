from rest_framework import generics
from .serializers import CustomerSerializer, UserAdminSerializer, UserRegisterSerializer
from .permissions import IsAdmin, IsCustomer
from .models import User
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import AllowAny

# Create your views here.
class UserListAPIView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserAdminSerializer
    permission_classes = [IsAdmin]

class CustomerRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [IsAdmin | IsCustomer]

    def get_object(self):
        obj = super().get_object()
        user = self.request.user

        if user.is_staff:
            return obj
        
        if obj.id == user.id:
            return obj
        
        raise PermissionDenied("You can't see other users' information")

class UserRegisterAPIView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = [AllowAny]
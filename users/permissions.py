from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        print("User:", request.user)
        print("Role:", getattr(request.user, "role", None))
        return request.user.is_authenticated and request.user.role == "admin"
    
class IsCustomer(BasePermission):
    def has_permission(self, request, view):
        print("User:", request.user)
        print("Role:", getattr(request.user, "role", None))
        return request.user.is_authenticated and request.user.role == "customer"
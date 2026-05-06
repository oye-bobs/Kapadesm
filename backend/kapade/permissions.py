from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsArtisan(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == "artisan")


class IsCustomer(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == "customer")


class IsOwner(BasePermission):
    """Object-level: allow only if obj.user or obj.artisan or obj.customer == request.user."""

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        for attr in ("user", "artisan", "customer"):
            owner = getattr(obj, attr, None)
            if owner == request.user:
                return True
        return False

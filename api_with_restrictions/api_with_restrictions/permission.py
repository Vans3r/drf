from rest_framework import permissions


class IsAdvertisementOwner(permissions.BasePermission):
    """
    Позволяет удалять объявление только его владельцу.
    """

    def has_object_permission(self, request, view, obj):
        if request.method in ['DELETE']:
            return obj.creator == request.user
        return True


class IsAdminUser(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_superuser



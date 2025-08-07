from rest_framework import permissions


class CreateCar(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.status == 'seller':
            return True
        return False


class CreateComment(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.status == 'buyer':
            return True
        return False


class OwnerOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.owner == request.user
from rest_framework.permissions import BasePermission


class IsSelfOrAdmin(BasePermission):


  def has_permission(self, request, view):
    if view.action == "list":
      return request.user.is_staff or request.user.is_superuser
    return True
  def has_object_permission(self, request, view, obj):
    if request.user.is_superuser or request.user.is_staff:
      return True
    
    return obj == request.user

  
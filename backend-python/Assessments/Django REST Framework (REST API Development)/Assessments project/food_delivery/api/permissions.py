from rest_framework import permissions


class IsOwner(permissions.BasePermission):
    """
    Object-level permission: only the owner of an Order can view/edit/delete it.
    Ties into Section A - Scenario 5 (object-level permission gap).
    """

    def has_object_permission(self, request, view, obj):
        return obj.owner_id == request.user.id

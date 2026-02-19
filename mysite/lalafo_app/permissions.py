from rest_framework import permissions

class CheckOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS: # get, head, options
            return True
        elif request.user == obj.owner:
            return True




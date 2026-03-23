def check_permission(current_user, permission):
   if current_user is None:
      return False
   return permission in current_user.get('permissions', [])
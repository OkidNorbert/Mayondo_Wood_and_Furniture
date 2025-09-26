from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required


def role_required(allowed_roles):
    """
    Decorator to check if user has required role.
    allowed_roles can be a string or list of strings.
    """
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapper(request, *args, **kwargs):
            user = request.user
            
            # Admin users have access to everything
            if user.is_superuser:
                return view_func(request, *args, **kwargs)
            
            # Check if user is staff (managers)
            if user.is_staff and 'manager' in allowed_roles:
                return view_func(request, *args, **kwargs)
            
            # Check if user is regular user (agents, warehouse staff)
            if not user.is_staff and 'staff' in allowed_roles:
                return view_func(request, *args, **kwargs)
            
            # If user doesn't have required role
            messages.error(request, 'You do not have permission to access this page.')
            return redirect('dashboard:home')
        
        return wrapper
    return decorator


def admin_required(view_func):
    """Decorator to require admin access"""
    return role_required(['admin'])(view_func)


def manager_required(view_func):
    """Decorator to require manager access"""
    return role_required(['manager'])(view_func)


def staff_required(view_func):
    """Decorator to require staff access"""
    return role_required(['staff'])(view_func)


from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from functools import wraps

def admin_required(view_func):
    @wraps(view_func)
    @login_required
    def _wrapped_view(request, *args, **kwargs):
        if request.user.role != 'admin' and not request.user.is_superuser:
            return HttpResponseForbidden("Access denied. Admin privileges required.")
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def donor_required(view_func):
    @wraps(view_func)
    @login_required
    def _wrapped_view(request, *args, **kwargs):
        if request.user.role != 'donor':
            return HttpResponseForbidden("Access denied. Donor privileges required.")
        return view_func(request, *args, **kwargs)
    return _wrapped_view
from functools import wraps
from django.http import HttpResponse


def simple_middleware(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        # BEFORE view executes
        print("im inside middleware")

        # Example condition
        if request.GET.get("block") == "1":
            return HttpResponse("Request blocked by decorator middleware")

        # Call the actual view
        response = view_func(request, *args, **kwargs)

        # AFTER view executes
        print("Hello user")

        return response

    return _wrapped_view
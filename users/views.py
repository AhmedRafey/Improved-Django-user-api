from django.http import JsonResponse
from users.models import User


# Create your views here.
def users_view(request):
    users = User.objects.all()
    total = users.count()

    data = []
    for u in users:
        data.append({"name": u.name, "email": u.email, "is_active": u.is_active})

    return JsonResponse({"total_count": total, "results": data})

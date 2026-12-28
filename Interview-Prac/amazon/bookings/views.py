from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .selectors import available_rooms
from .validators import parse_search


@require_GET
def availability(request):
    try:
        start, end, guests = parse_search(request.GET)
    except ValueError as exc:
        return JsonResponse({"error": str(exc)}, status=400)

    rooms = available_rooms(start, end, guests)
    return JsonResponse({"rooms": list(rooms.values("id", "name", "capacity"))})

import json
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.csrf import csrf_exempt
from .models import Note


def note_data(note):
    return {"id": note.id, "title": note.title, "content": note.content, "created_at": note.created_at.isoformat(), "updated_at": note.updated_at.isoformat()}


def validate_payload(data):
    if not isinstance(data, dict):
        return None, "A JSON object is required"
    title = data.get("title")
    content = data.get("content")
    if not isinstance(title, str) or not title.strip() or len(title.strip()) > 120:
        return None, "title must contain 1 to 120 characters"
    if not isinstance(content, str) or len(content) > 10000:
        return None, "content must be text up to 10000 characters"
    return {"title": title.strip(), "content": content.strip()}, None


def body_data(request):
    try:
        return json.loads(request.body or b"{}"), None
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None, "Request body must be valid JSON"


def home(request):
    return render(request, "notes/home.html", {"notes": Note.objects.all()})


def create_from_form(request):
    if request.method != "POST":
        return HttpResponse("Method not allowed", status=405)
    payload, error = validate_payload({"title": request.POST.get("title"), "content": request.POST.get("content")})
    if error:
        return render(request, "notes/home.html", {"notes": Note.objects.all(), "error": error}, status=422)
    Note.objects.create(**payload)
    return redirect("home")


def health(_request):
    Note.objects.count()
    return JsonResponse({"status": "ok", "service": "StudyShelf"})


@csrf_exempt
def note_collection(request):
    if request.method == "GET":
        return JsonResponse([note_data(note) for note in Note.objects.all()], safe=False)
    if request.method != "POST":
        return JsonResponse({"error": "Method not allowed"}, status=405)
    data, error = body_data(request)
    if error:
        return JsonResponse({"error": error}, status=400)
    payload, error = validate_payload(data)
    if error:
        return JsonResponse({"error": error}, status=422)
    note = Note.objects.create(**payload)
    return JsonResponse(note_data(note), status=201)


@csrf_exempt
def note_detail(request, note_id):
    note = get_object_or_404(Note, pk=note_id)
    if request.method == "GET":
        return JsonResponse(note_data(note))
    if request.method == "PUT":
        data, error = body_data(request)
        if error:
            return JsonResponse({"error": error}, status=400)
        payload, error = validate_payload(data)
        if error:
            return JsonResponse({"error": error}, status=422)
        note.title = payload["title"]
        note.content = payload["content"]
        note.save()
        return JsonResponse(note_data(note))
    if request.method == "DELETE":
        note.delete()
        return HttpResponse(status=204)
    return JsonResponse({"error": "Method not allowed"}, status=405)

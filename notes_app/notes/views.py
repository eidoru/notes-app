import requests
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404
from django.shortcuts import render, redirect

from .forms import NoteForm
from .models import Note


def note_list(request):
    note_list = Note.objects.order_by("-pub_date")
    context = {"note_list": note_list}

    return render(request, "notes/note_list.html", context)


def note_view(request, note_id):
    note = get_object_or_404(Note, pk=note_id)
    context = {"note": note}

    return render(request, "notes/note_view.html", context)


def note_create(request):
    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save()
            note.save()
            return redirect("list")
    else:
        form = NoteForm()
    context = {"form": form}

    return render(request, "notes/note_create.html", context)


def note_edit(request, note_id):
    note = get_object_or_404(Note, pk=note_id)

    if request.method == "POST":
        form = NoteForm(request.POST, instance=note)

        if form.is_valid():
            form.save()
            return redirect("list")
    else:
        form = NoteForm(instance=note)
    context = {"form": form, "note": note}

    return render(request, "notes/note_edit.html", context)


def note_delete(request, note_id):
    note = get_object_or_404(Note, pk=note_id)

    if request.method == "POST":
        note.delete()
        return redirect("list")

    return redirect("list")


# --- Fun page: Cat Facts + Animechan integration ---

def fun_page(request):
    """Renders the page with the cat fact / anime quote widgets."""
    return render(request, "notes/fun.html")


def api_cat_fact(request):
    """
    Server-side proxy for the Cat Facts API.
    https://catfact.ninja/#/Facts/getRandomFact
    """
    try:
        response = requests.get("https://catfact.ninja/fact", timeout=5)
        response.raise_for_status()
        data = response.json()
        return JsonResponse({"fact": data.get("fact", "No fact returned.")})
    except (requests.RequestException, ValueError):
        return JsonResponse(
            {"error": "Couldn't reach the Cat Facts API right now. Try again in a moment."},
            status=502,
        )


def api_anime_quote(request):
    """
    Server-side proxy for the Animechan API.
    https://animechan.io/ -- GET https://api.animechan.io/v1/quotes/random
    """
    try:
        response = requests.get("https://api.animechan.io/v1/quotes/random", timeout=5)
        response.raise_for_status()
        payload = response.json()
        data = payload.get("data", {})

        quote = {
            "content": data.get("content", "No quote returned."),
            "anime": data.get("anime", {}).get("name", "Unknown anime"),
            "character": data.get("character", {}).get("name", "Unknown character"),
        }
        return JsonResponse(quote)
    except (requests.RequestException, ValueError):
        return JsonResponse(
            {"error": "Couldn't reach the Animechan API right now. Try again in a moment."},
            status=502,
        )

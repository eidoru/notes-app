from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.shortcuts import render, redirect

from .forms import NoteForm
from .models import Note


def index(request):
    note_list = Note.objects.order_by("-pub_date")
    context = {"note_list": note_list}

    return render(request, "notes/index.html", context)


def view_note(request, note_id):
    note = get_object_or_404(Note, pk=note_id)
    context = {"note": note}

    return render(request, "notes/view_note.html", context)


def create_note(request):
    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save()
            note.save()
            return redirect("index")
    else:
        form = NoteForm()
    context = {"form": form}

    return render(request, "notes/create_note.html", context)


def edit_note(request):
    response = "You're editing a note."
    return HttpResponse(response)


def delete_note(request):
    response = "You're deleting a note"
    return HttpResponse(response)

from django.http import HttpResponse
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
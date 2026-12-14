from django.urls import path
from . import views

urlpatterns = [path("", views.home, name="home"), path("notes/create", views.create_from_form, name="create-note"), path("health", views.health, name="health"), path("api/notes", views.note_collection, name="note-list"), path("api/notes/<int:note_id>", views.note_detail, name="note-detail")]

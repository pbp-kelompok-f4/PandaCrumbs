from .api import RecipeViewSet
from django.urls import path
from . import views

app_name = "recipes"
urlpatterns = [
    path("api/", RecipeViewSet.as_view({"get": "list", "post": "create"}), name="api-list"),
    path("api/<int:pk>/", RecipeViewSet.as_view({"get": "retrieve", "put": "update", "patch": "partial_update", "delete": "destroy"}), name="api-detail"),
    path("api/<int:pk>/bookmark/", RecipeViewSet.as_view({"post": "bookmark"}), name="api-bookmark"),
    path("", views.index, name="index"),
    path("add/", views.edit, name="add"),
    path("<int:pk>/", views.detail, name="detail"),
    path("<int:pk>/edit/", views.edit, name="edit"),
    path("<int:pk>/delete/", views.delete, name="delete"),
    path("<int:pk>/bookmark/", views.bookmark, name="bookmark"),
]

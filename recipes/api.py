from rest_framework.renderers import JSONRenderer
from django.db.models import Exists, OuterRef, Q
from django.http import QueryDict
from rest_framework.exceptions import NotAuthenticated
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticatedOrReadOnly, SAFE_METHODS
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from .models import Bookmark, Recipe
from .serializers import BookmarkSerializer, RecipeSerializer


class RecipePermission(IsAuthenticatedOrReadOnly):
    def has_object_permission(self, request, view, obj):
        return request.method in SAFE_METHODS or view.action == 'bookmark' or obj.author_id == request.user.pk


class RecipeViewSet(ModelViewSet):
    renderer_classes = [JSONRenderer]
    serializer_class = RecipeSerializer
    permission_classes = [RecipePermission]

    def handle_exception(self, exc):
        response = super().handle_exception(exc)
        if isinstance(exc, NotAuthenticated):
            response.data['code'] = 'not_authenticated'
        return response

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    @action(detail=True, methods=['post'])
    def bookmark(self, request, pk=None):
        recipe = self.get_object()
        data = BookmarkSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        saved = data.validated_data['saved']
        if saved:
            Bookmark.objects.get_or_create(user=request.user, recipe=recipe)
        else:
            Bookmark.objects.filter(user=request.user, recipe=recipe).delete()
        recipe.is_saved = saved
        return Response(self.get_serializer(recipe).data)

    def get_queryset(self):
        user = self.request.user
        params = self.request.query_params if self.action in ('list', 'retrieve') else QueryDict()
        tab = params.get('tab', 'all')
        if tab in ('mine', 'saved') and not user.is_authenticated:
            raise NotAuthenticated()
        saved = Bookmark.objects.filter(user=user) if user.is_authenticated else Bookmark.objects.none()
        recipes = Recipe.objects.select_related('author')
        if tab == 'mine':
            recipes = recipes.filter(author=user)
        elif tab == 'saved':
            recipes = recipes.filter(bookmark__user=user)
        query = params.get('q', '').strip()[:120]
        if query:
            recipes = recipes.filter(Q(title__icontains=query) | Q(ingredients__icontains=query))
        ingredients = list(dict.fromkeys(
            value.strip()[:40] for value in params.getlist('ingredient') if value.strip()
        ))[:12]
        for ingredient in ingredients:
            recipes = recipes.filter(ingredients__icontains=ingredient)
        if params.get('quick') == '1':
            recipes = recipes.filter(minutes__lt=30)
        return recipes.annotate(is_saved=Exists(saved.filter(recipe_id=OuterRef('pk'))))

from django.templatetags.static import static
from rest_framework import serializers

from .models import Recipe


class RecipeSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.username', read_only=True)
    is_saved = serializers.BooleanField(read_only=True, default=False)
    is_owner = serializers.SerializerMethodField()
    portions = serializers.IntegerField(min_value=1, max_value=32767, required=False)
    minutes = serializers.IntegerField(min_value=1, max_value=32767, required=False)

    def get_is_owner(self, recipe):
        return recipe.author_id == self.context['request'].user.pk

    def to_representation(self, instance):
        data = super().to_representation(instance)
        if not data['image_url'] and instance.demo_image:
            data['image_url'] = self.context['request'].build_absolute_uri(
                static('main/images/' + instance.demo_image)
            )
        return data

    class Meta:
        model = Recipe
        fields = (
            'id', 'author', 'author_name', 'title', 'ingredients', 'steps',
            'portions', 'minutes', 'image_url', 'created_at', 'is_saved', 'is_owner',
        )
        read_only_fields = ('id', 'author', 'author_name', 'created_at', 'is_saved', 'is_owner')


class BookmarkSerializer(serializers.Serializer):
    saved = serializers.BooleanField()

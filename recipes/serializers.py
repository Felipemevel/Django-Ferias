from rest_framework import serializers

class RecipeSerializer(serializers.Serializer):
    
    id: serializers.IntegerField = serializers.IntegerField()
    title: serializers.CharField = serializers.CharField(
        max_length=65
    )
    description: serializers.CharField = serializers.CharField(
        max_length=165
    )
    ...
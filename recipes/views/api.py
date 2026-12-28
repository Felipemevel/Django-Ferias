from django.http import HttpResponse 
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from ..models import Recipe
from ..serializers import RecipeSerializer

@api_view(http_method_names=['get'])
def recipe_api_list(request) -> Response:

    recipes = Recipe.objects.get_published()[:10]
    serializer = RecipeSerializer(instance=recipes, many=True)
    
    return Response(serializer.data)

@api_view(http_method_names=['get'])
def recipe_api_detail(request, pk) -> Response:

    recipe = Recipe.objects.get_published().filter(pk=pk).first()

    if recipe:
        serializer = RecipeSerializer(instance=recipe, many=False)

        return Response(serializer.data)
    else:
        return Response({
            'detail': 'Falha na busca'
        }, status=status.HTTP_404_NOT_FOUND)

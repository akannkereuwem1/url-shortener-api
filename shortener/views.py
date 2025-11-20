from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter, OpenApiExample
from drf_spectacular.types import OpenApiTypes
from .models import URL
from .serializers import URLserializer, URLStatsSerializer
from django.shortcuts import get_object_or_404
from django.db.models import F


@extend_schema_view(
    list=extend_schema(
        summary="List all short URLs",
        description="Retrieve a list of  all shortened URLs in the system.",
        tags=["URL"]
    ),
    create=extend_schema(
        summary="Create a new short URL",
        description="Create a new shortened URL. The system will automatically generate a unique short code.",
        tags=["URLs"],
        examples=[
            OpenApiExample(
                'Valid URL Example',
                value={'url': 'https://www.example.com/some/long/url'},
                request_only=True,
            ),
        ]
    ),
    retrieve=extend_schema(
        summary="Retrieve original URL",
        description="Retrieve the original URL using the short code. This will increment the access count.",
        tags=["URLs"]
    ),
    update=extend_schema(
        summary="Update a short URL",
        description="Update the original URL assoiated with a short code.",
        tags=["URLs"]
    ),
    destroy=extend_schema(
        summary="Delete a short URL",
        description="Permanently delete a shortened URL and its statistics",
        tags=["URLs"]
    ),
)
class URLViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing URL shortening operations.

    Provides CRUD operations for shortened URLs and statistics tracking
    """

    queryset = URL.objects.all()
    serializer_class  = URLserializer
    lookup_field = 'short_code'
    lookup_url_kwargs = 'short_code'


    def create(self, request, *args, **kwargs):
        """
        Create a new short URL
        
        Accepts a long URL and returns a shortened version with a unique code.
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    def retrieve(self, request, *args, **kwargs):
        """
        Retrive the original Url from a short code

        This endpoint also increments the access count for analytics.
        """
        instance = self.get_object()
        instance.access_count += 1
        instance.save(update_fields=['access_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    def update(self, request, *args,**kwargs):

        """
        Update an existing short URL

        Allows changing the destination URL while keeping the same short code.
        """

        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=False)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    def destroy(self, request, *args, **kwargs):
        """
        Delete an existing short URL

        This permanently removes the short URL and all associated data
        """

        instance = self.get_object()
        
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)

    @extend_schema(
        summary="Get URL statistics",
        description="Retrieve access statistics for a shortened URL, including the number of times it has beed accessed",
        responses={200:URLStatsSerializer},
        tags=["Statistics"]
    )

    @action(detail=True, methods=['get'], url_path='stats')
    def get_stats(self, request, short_code=None):
        """
        Get statistics for a short URL
        
        Returns the access count and other metadata for the specified short URL
        """

        instance = self.get_object()
        serializer = URLStatsSerializer(instance)
        return Response(serializer.data)
    
        # Create your views here.

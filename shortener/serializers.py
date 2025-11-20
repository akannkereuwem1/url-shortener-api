from rest_framework import serializers
from django.core.validators import URLValidator
from django.core.exceptions import ValidationError
from drf_spectacular.utils import extend_schema_field
from .models import URL



class URLserializer(serializers.ModelSerializer):  
    """
    Serializer for creating, retrieving and updating URLS

    Handles creation, retrieval, and updating of shortened URLs.    
    """

    url = serializers.URLField(
        help_text="The original long URL to be shortened",
        required=True
    )
    short_code = serializers.CharField(
        help_text="Unique short code for the URL (auto generated)",
        read_only=True
    )
    id = serializers.IntegerField(
        help_text="Unique identifier for the URL entry",
        read_only=True
    )
    created_at = serializers.DateTimeField(
        help_text="Timestamp when the short URL was created",
        read_only=True
    )
    updated_at = serializers.DateTimeField(
        help_text = "Timestamp when the short URL was last updated",
        read_only = True        
    )
    class Meta:
        model = URL
        fields = ['id', 'url', 'short_code', 'created_at', 'updated_at']
        read_only_fields = ['id', 'short_code', 'created_at', 'updated_at']

    def validate_url(self, value):
        """Validate that the provided URL is properly formatted"""

        validator = URLValidator()
        try:
            validator(value)
        except ValidationError:
            raise serializers.ValidationError("Please enter a valid URL")
        return value

class URLStatsSerializer(serializers.ModelSerializer):
    """
    Serializer for the URL statistics.

    Includes access count and other analytics data.
    """

    access_count = serializers.IntegerField(
        help_text="Number of times this short URL has been accessed",
        read_only = True
    )
    class Meta:
        model = URL
        fields = ['id', 'url', 'short_code', 'created_at', 'updated_at', 'access_count']    
        read_only_fields = ['id', 'short_code', 'created_at', 'updated_at', 'access_count']

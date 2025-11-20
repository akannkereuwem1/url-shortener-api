from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import URL

class URLShortenerTestCase(TestCase):
    def setUp(self):
        """Set up test client and sample data"""
        self.client = APIClient()
        self.valid_url = "https://www.example.com/test"
        self.invalid_url = "not-a-valid-url"
        
    def test_create_short_url(self):
        """Test creating a new short URL"""
        response = self.client.post('/api/shorten/', {
            'url': self.valid_url
        }, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('short_code', response.data)
        self.assertEqual(response.data['url'], self.valid_url)
        
    def test_create_short_url_invalid(self):
        """Test creating a short URL with invalid data"""
        response = self.client.post('/api/shorten/', {
            'url': self.invalid_url
        }, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        
    def test_retrieve_short_url(self):
        """Test retrieving an original URL"""
        # First create a URL
        create_response = self.client.post('/api/shorten/', {
            'url': self.valid_url
        }, format='json')
        short_code = create_response.data['short_code']
        
        # Then retrieve it
        response = self.client.get(f'/api/shorten/{short_code}/')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['url'], self.valid_url)
        
    def test_retrieve_nonexistent_url(self):
        """Test retrieving a non-existent short URL"""
        response = self.client.get('/api/shorten/nonexistent/')
        
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        
    def test_update_short_url(self):
        """Test updating an existing short URL"""
        # First create a URL
        create_response = self.client.post('/api/shorten/', {
            'url': self.valid_url
        }, format='json')
        short_code = create_response.data['short_code']
        
        # Then update it
        new_url = "https://www.example.com/updated"
        response = self.client.put(f'/api/shorten/{short_code}/', {
            'url': new_url
        }, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['url'], new_url)
        
    def test_delete_short_url(self):
        """Test deleting a short URL"""
        # First create a URL
        create_response = self.client.post('/api/shorten/', {
            'url': self.valid_url
        }, format='json')
        short_code = create_response.data['short_code']
        
        # Then delete it
        response = self.client.delete(f'/api/shorten/{short_code}/')
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        
        # Verify it's deleted
        get_response = self.client.get(f'/api/shorten/{short_code}/')
        self.assertEqual(get_response.status_code, status.HTTP_404_NOT_FOUND)
        
    def test_get_statistics(self):
        """Test getting statistics for a short URL"""
        # First create a URL
        create_response = self.client.post('/api/shorten/', {
            'url': self.valid_url
        }, format='json')
        short_code = create_response.data['short_code']
        
        # Access it a few times
        self.client.get(f'/api/shorten/{short_code}/')
        self.client.get(f'/api/shorten/{short_code}/')
        
        # Get statistics
        response = self.client.get(f'/api/shorten/{short_code}/stats/')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access_count', response.data)
        self.assertEqual(response.data['access_count'], 2)
        
    def test_access_count_increments(self):
        """Test that access count increments correctly"""
        # Create a URL
        create_response = self.client.post('/api/shorten/', {
            'url': self.valid_url
        }, format='json')
        short_code = create_response.data['short_code']
        
        # Access it multiple times
        for i in range(5):
            self.client.get(f'/api/shorten/{short_code}/')
        
        # Check the count
        stats_response = self.client.get(f'/api/shorten/{short_code}/stats/')
        self.assertEqual(stats_response.data['access_count'], 5)

    def test_multiple_urls(self):
        """Test creating multiple URLs"""
        for i in range(100):
            response = self.client.post('/api/shorten/', {
                'url': f'https://www.example.com/test{i}'
            }, format='json')
            self.assertEqual(response.status_code, status.HTTP_201_CREATED)
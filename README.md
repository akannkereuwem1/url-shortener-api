# URL Shortener API

A RESTful API for shortening URLs and tracking access statistics.

## Features

- ✅ Create shortened URLs with auto-generated unique codes
- ✅ Retrieve original URLs from short codes
- ✅ Update existing short URLs
- ✅ Delete short URLs
- ✅ Track access statistics (view counts)
- ✅ Full API documentation with Swagger UI

## Tech Stack

- **Backend Framework:** Django 4.x
- **API Framework:** Django REST Framework
- **Database:** SQLite (development) / PostgreSQL (production)
- **Documentation:** drf-spectacular (OpenAPI/Swagger)

## Installation

### Prerequisites

- Python 3.8+
- pip
- virtualenv (recommended)

### Setup

1. **Clone the repository:**

   ```bash

   ```

git clone <your-repo-url>
cd urlshortener

````

2. **Create and activate virtual environment:**
   ```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
````

3. **Install dependencies:**

   ```bash

   ```

pip install -r requirements.txt

````

4. **Run migrations:**
   ```bash
python manage.py migrate
````

5. **Start the development server:**

   ```bash

   ```

python manage.py runserver

````

The API will be available at:
**http://127.0.0.1:8000/api/**

---

## API Documentation

Once the server is running, access:

- **Swagger UI:** http://127.0.0.1:8000/api/docs/
- **ReDoc:** http://127.0.0.1:8000/api/redoc/
- **OpenAPI Schema:** http://127.0.0.1:8000/api/schema/

---

## API Endpoints

| Method | Endpoint | Description | Status Codes |
|--------|------------------------------|-------------------------------|---------------------|
| POST | /api/shorten/ | Create a new short URL | 201, 400 |
| GET | /api/shorten/<short_code>/ | Retrieve original URL | 200, 404 |
| PUT | /api/shorten/<short_code>/ | Update short URL | 200, 400, 404 |
| DELETE | /api/shorten/<short_code>/ | Delete short URL | 204, 404 |
| GET | /api/shorten/<short_code>/stats/ | Get access statistics | 200, 404 |

---

## Usage Examples

### **Create a Short URL**
**Request:**
```bash
POST /api/shorten/
Content-Type: application/json

{
  "url": "https://www.example.com/some/long/url"
}
````

**Response (201 Created):**

```json
{
  "id": 1,
  "url": "https://www.example.com/some/long/url",
  "short_code": "abc123",
  "created_at": "2025-11-20T12:00:00Z",
  "updated_at": "2025-11-20T12:00:00Z"
}
```

### **Retrieve Original URL**

**Request:**

```bash
GET /api/shorten/abc123/
```

**Response (200 OK):**

```json
{
  "id": 1,
  "url": "https://www.example.com/some/long/url",
  "short_code": "abc123",
  "created_at": "2025-11-20T12:00:00Z",
  "updated_at": "2025-11-20T12:00:00Z"
}
```

### **Update Short URL**

**Request:**

```bash
PUT /api/shorten/abc123/
Content-Type: application/json

{
  "url": "https://www.example.com/updated/url"
}
```

**Response (200 OK):**

```json
{
  "id": 1,
  "url": "https://www.example.com/updated/url",
  "short_code": "abc123",
  "created_at": "2025-11-20T12:00:00Z",
  "updated_at": "2025-11-20T12:30:00Z"
}
```

### **Delete Short URL**

**Request:**

```bash
DELETE /api/shorten/abc123/
```

**Response (204 No Content):**
_(Empty body)_

### **Get Statistics**

**Request:**

```bash
GET /api/shorten/abc123/stats/
```

**Response (200 OK):**

```json
{
  "id": 1,
  "url": "https://www.example.com/some/long/url",
  "short_code": "abc123",
  "created_at": "2025-11-20T12:00:00Z",
  "updated_at": "2025-11-20T12:00:00Z",
  "access_count": 10
}
```

---

## Error Responses

### **400 Bad Request**

```json
{
  "url": ["Please enter a valid URL"]
}
```

### **404 Not Found**

```json
{
  "detail": "Not found."
}
```

---

## Testing

Run tests:

```bash
python manage.py test
```

Run with coverage:

```bash
pip install coverage
coverage run --source='.' manage.py test
coverage report
```

---

## Project Structure

```
urlshortener/
├── shortener/              # Main app
│   ├── models.py          # URL model
│   ├── serializers.py     # DRF serializers
│   ├── views.py           # API views
│   ├── urls.py            # App URLs
│   └── tests.py           # Test cases
├── urlshortener/          # Project settings
│   ├── settings.py        # Django settings
│   └── urls.py            # Project URLs
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

---

## Future Enhancements

- Add user authentication
- Implement rate limiting
- Add custom short codes
- Implement URL expiration
- Add analytics dashboard
- Deploy to production

---

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

## License

This project is licensed under the **MIT License**.

---

## Contact

For questions or feedback, please open an issue on GitHub.

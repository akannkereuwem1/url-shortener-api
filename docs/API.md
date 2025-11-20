# URL Shortener API Documentation

## Overview

The **URL Shortener API** provides a simple and efficient way to shorten long URLs and track their usage statistics. This RESTful API supports full CRUD operations and analytics.

**Version:** 1.0.0
**Base URL:** `http://127.0.0.1:8000/api`
**Content-Type:** `application/json`

---

## Table of Contents

1. [Authentication](#authentication)
2. [Endpoints](#endpoints)

   - [Create Short URL](#1-create-short-url)
   - [Retrieve Original URL](#2-retrieve-original-url)
   - [Update Short URL](#3-update-short-url)
   - [Delete Short URL](#4-delete-short-url)
   - [Get URL Statistics](#5-get-url-statistics)
   - [List All URLs](#6-list-all-urls)

3. [Error Handling](#error-handling)
4. [Rate Limiting](#rate-limiting)
5. [Examples](#examples)

---

## Authentication

This API does **not** require authentication. All endpoints are publicly accessible.

> **Note:** For production, implement authentication and authorization.

---

## Endpoints

---

### 1. Create Short URL

Creates a new shortened URL with an automatically generated unique code.

#### **Request**

**Method:** `POST`
**Endpoint:** `/shorten/`
**Content-Type:** `application/json`

#### **Request Body**

| Field | Type   | Required | Description                                  |
| ----- | ------ | -------- | -------------------------------------------- |
| url   | string | Yes      | The long URL to be shortened. Must be valid. |

#### **Example Request**

```json
{
  "url": "https://www.example.com/some/very/long/url/that/needs/shortening"
}
```

#### **Success Response (201 Created)**

```json
{
  "id": 1,
  "url": "https://www.example.com/some/very/long/url/that/needs/shortening",
  "short_code": "abc123",
  "created_at": "2025-11-20T12:00:00Z",
  "updated_at": "2025-11-20T12:00:00Z"
}
```

#### **Error Response (400 Bad Request)**

```json
{
  "url": ["Please enter a valid URL"]
}
```

#### **cURL Example**

```bash
curl -X POST http://127.0.0.1:8000/api/shorten/ \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.example.com/some/long/url"}'
```

---

### 2. Retrieve Original URL

Retrieves the original URL using the short code. Automatically increments access count.

#### **Request**

**Method:** `GET`
**Endpoint:** `/shorten/{short_code}/`

#### **Path Parameters**

| Parameter  | Type   | Required | Description       |
| ---------- | ------ | -------- | ----------------- |
| short_code | string | Yes      | Unique short code |

#### **Success Response (200 OK)**

```json
{
  "id": 1,
  "url": "https://www.example.com/some/very/long/url/that/needs/shortening",
  "short_code": "abc123",
  "created_at": "2025-11-20T12:00:00Z",
  "updated_at": "2025-11-20T12:00:00Z"
}
```

#### **Error Response (404 Not Found)**

```json
{
  "detail": "Not found."
}
```

#### **cURL Example**

```bash
curl -X GET http://127.0.0.1:8000/api/shorten/abc123/
```

> **Note:** Accessing this endpoint increments the `access_count`.

---

### 3. Update Short URL

Updates the original URL associated with the short code.

#### **Request**

**Method:** `PUT`
**Endpoint:** `/shorten/{short_code}/`

#### **Request Body**

| Field | Type   | Required | Description |
| ----- | ------ | -------- | ----------- |
| url   | string | Yes      | New URL     |

#### **Example Request**

```json
{
  "url": "https://www.example.com/updated/url"
}
```

#### **Success Response (200 OK)**

```json
{
  "id": 1,
  "url": "https://www.example.com/updated/url",
  "short_code": "abc123",
  "created_at": "2025-11-20T12:00:00Z",
  "updated_at": "2025-11-20T12:30:00Z"
}
```

#### **cURL Example**

```bash
curl -X PUT http://127.0.0.1:8000/api/shorten/abc123/ \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.example.com/updated/url"}'
```

---

### 4. Delete Short URL

Deletes a shortened URL.

#### **Request**

**Method:** `DELETE`
**Endpoint:** `/shorten/{short_code}/`

#### **Success Response (204 No Content)**

```
(No content)
```

#### **cURL Example**

```bash
curl -X DELETE http://127.0.0.1:8000/api/shorten/abc123/
```

---

### 5. Get URL Statistics

Retrieves analytics such as access count.

#### **Request**

**Method:** `GET`
**Endpoint:** `/shorten/{short_code}/stats/`

#### **Success Response (200 OK)**

```json
{
  "id": 1,
  "url": "https://www.example.com/some/very/long/url/that/needs/shortening",
  "short_code": "abc123",
  "created_at": "2025-11-20T12:00:00Z",
  "updated_at": "2025-11-20T12:00:00Z",
  "access_count": 42
}
```

#### **cURL Example**

```bash
curl -X GET http://127.0.0.1:8000/api/shorten/abc123/stats/
```

---

### 6. List All URLs

Lists all shortened URLs with pagination.

#### **Request**

**Method:** `GET`
**Endpoint:** `/shorten/`

#### **Example Request**

```
GET /api/shorten/?page=1&page_size=10
```

#### **Success Response (200 OK)**

```json
{
  "count": 100,
  "next": "http://127.0.0.1:8000/api/shorten/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "url": "https://www.example.com/url1",
      "short_code": "abc123",
      "created_at": "2025-11-20T12:00:00Z",
      "updated_at": "2025-11-20T12:00:00Z"
    },
    {
      "id": 2,
      "url": "https://www.example.com/url2",
      "short_code": "def456",
      "created_at": "2025-11-20T13:00:00Z",
      "updated_at": "2025-11-20T13:00:00Z"
    }
  ]
}
```

#### **cURL Example**

```bash
curl -X GET http://127.0.0.1:8000/api/shorten/
```

---

## Error Handling

The API uses standard HTTP status codes.

| Status Code | Meaning      |
| ----------- | ------------ |
| 200         | OK           |
| 201         | Created      |
| 204         | No Content   |
| 400         | Bad Request  |
| 404         | Not Found    |
| 500         | Server Error |

#### **Error Format**

```json
{
  "field_name": ["Error message"]
}
```

Or:

```json
{
  "detail": "Error message"
}
```

---

## Rate Limiting

Not implemented. Suggested limits:

- 100 requests/hour/IP
- 1000 requests/day/IP

---

## Examples

### **Complete Workflow**

#### 1. Create a Short URL

```bash
curl -X POST http://127.0.0.1:8000/api/shorten/ \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.example.com/my/long/url"}'
```

#### 2. Access Multiple Times

```bash
curl -X GET http://127.0.0.1

```

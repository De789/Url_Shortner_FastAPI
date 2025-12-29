# URL Shortener Service

A simple URL shortener service built using FastAPI.

## Features
- Generate short URLs
- Redirect to original URL
- Track click counts
- In-memory storage (no database)

<!-- Requirements : -->
Python 3.8+
FastAPI
Uvicorn (for running the server)


Run the FastAPI server:
uvicorn main:app --reload

Request :
(POST /shorten
Content-Type: application/json

{
  "long_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
}
)

Response:
{
  "short_url": "http://localhost:8000/Ab9XqP"
}

Access a Short URL

Visit http://localhost:8000/Ab9XqP in your browser, and it will redirect you to the original URL.
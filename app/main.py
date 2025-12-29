from fastapi import FastAPI,HTTPException
from fastapi.responses import RedirectResponse
from app.store import url_store
from app.utils import generate_short_code
from app.models import url_request,url_response

app = FastAPI(title="URL Shortener Service")

BASE_URL = "http://localhost:8000"

@app.post("/shorten",response_model=url_response)
def shorten_url(request:url_request):
    short_code=generate_short_code()

    while short_code in url_store:
        short_code=generate_short_code()
    
    url_store[short_code] = {
        "long_url": request.long_url,
        "clicks": 0
    }

    return {"short_url": f"{BASE_URL}/{short_code}"}

@app.get("/{short_code}")
def redirect_url(short_code: str):
    if short_code not in url_store:
        raise HTTPException(status_code=404, detail="URL not found")

    url_store[short_code]["clicks"] += 1
    return RedirectResponse(url_store[short_code]["long_url"])


@app.get("/stats/{short_code}")
def url_stats(short_code: str):
    if short_code not in url_store:
        raise HTTPException(status_code=404, detail="URL not found")

    return {
        "long_url": url_store[short_code]["long_url"],
        "clicks": url_store[short_code]["clicks"]
    }

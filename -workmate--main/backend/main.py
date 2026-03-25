from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from scraper import scrape_amazon_india
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

print("Starting FastAPI server...")
app = FastAPI()
print("FastAPI app created.")

# Enable CORS for frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this to your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ScrapeRequest(BaseModel):
    url: str

class ScrapeResult(BaseModel):
    platform: str
    price: str
    link: str
    affiliateLink: str
    image: str

class ScrapeResponse(BaseModel):
    title: str
    productImage: str
    results: List[ScrapeResult]

@app.post("/api/scrape", response_model=ScrapeResponse)
async def scrape_product(request: ScrapeRequest):
    # Check if the URL is valid
    if not request.url:
        raise HTTPException(status_code=400, detail="URL is required")
    
    # Check if it's Amazon India
    if "amazon.in" not in request.url:
        # In a real app, you would have different scrapers for different sites
        # For now, only handle Amazon India
        pass
    
    try:
        data = await scrape_amazon_india(request.url)
        
        # If no results were found, raise an error
        if not data["results"]:
            raise HTTPException(status_code=404, detail="No price data found for this product")
            
        return data
        
    except Exception as e:
        print(f"Server error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def read_root():
    return {"message": "[Zenith Price] Elite Intelligence Engine API is running."}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

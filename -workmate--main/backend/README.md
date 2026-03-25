# [Zenith Price] Elite Backend

This is the FastAPI backend for the [Zenith Price] Elite price intelligence engine. It uses Playwright to scrape real-time price data from Amazon India.

## Prerequisites

- Python 3.8+
- Node.js (for Playwright browser installation)

## Installation

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Install Playwright browsers:
   ```bash
   playwright install chromium
   ```

## Running the Server

Start the FastAPI server:
```bash
uvicorn main:app --reload --port 8000
```

The server will be available at `http://localhost:8000`.

## API Endpoints

- `POST /api/scrape`: Takes a JSON body with a `url` field and returns product intelligence.
  ```json
  {
    "url": "https://www.amazon.in/dp/B0CX28K5Y2"
  }
  ```

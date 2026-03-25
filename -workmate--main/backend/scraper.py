from playwright.async_api import async_playwright
import asyncio
import re

async def scrape_amazon_india(url: str):
    async with async_playwright() as p:
        # Launch browser in headless mode
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        )
        page = await context.new_page()
        
        try:
            # Go to URL with a timeout
            await page.goto(url, wait_until="domcontentloaded", timeout=60000)
            
            # Wait for key elements to appear
            await page.wait_for_selector("#productTitle", timeout=10000)
            
            # Extract title
            title_element = await page.query_selector("#productTitle")
            title = await title_element.inner_text() if title_element else "Product Title Not Found"
            title = title.strip()
            
            # Extract image
            image_element = await page.query_selector("#landingImage")
            image_url = await image_element.get_attribute("src") if image_element else "https://picsum.photos/seed/product/400/400"
            
            # Extract price - there are several selectors for Amazon price
            price_selectors = [
                ".a-price-whole",
                "#priceblock_ourprice",
                "#priceblock_dealprice",
                ".a-offscreen"
            ]
            
            price = "Price Not Found"
            for selector in price_selectors:
                price_element = await page.query_selector(selector)
                if price_element:
                    price_text = await price_element.inner_text()
                    # Clean the price string (remove symbols like ₹, ,, etc. and just keep numbers)
                    clean_price = re.sub(r'[^\d.]', '', price_text)
                    if clean_price:
                        # Format as ₹ price
                        price = f"₹{clean_price}"
                        break
            
            # Prepare result
            result = {
                "platform": "Amazon India",
                "price": price,
                "link": url,
                "affiliateLink": url, # For now, just return the same URL
                "image": image_url
            }
            
            return {
                "title": title,
                "productImage": image_url,
                "results": [result]
            }
            
        except Exception as e:
            print(f"Error scraping {url}: {e}")
            return {
                "title": "Error fetching data",
                "productImage": "https://picsum.photos/seed/error/400/400",
                "results": []
            }
        finally:
            await browser.close()

# Quick test if run directly
if __name__ == "__main__":
    test_url = "https://www.amazon.in/dp/B0CX28K5Y2" # Example product
    loop = asyncio.get_event_loop()
    data = loop.run_until_complete(scrape_amazon_india(test_url))
    print(data)

import os
import json
import logging

logger = logging.getLogger(__name__)

import requests
from dotenv import load_dotenv
from langchain_core.tools import tool

load_dotenv()
RAPIDAPI_KEY = os.environ.get("RAPIDAPI_KEY")

RAPIDAPI_HOST = "real-time-amazon-data.p.rapidapi.com"
HEADERS = {
    "x-rapidapi-key": RAPIDAPI_KEY,
    "x-rapidapi-host": RAPIDAPI_HOST
}

@tool
def search_products(query: str, max_price: float = None) -> list:
    """Search products using Real-Time Amazon Data API."""
    logger.info(f"Searching for: {query} with max price: {max_price}")
    
    url = "https://real-time-amazon-data.p.rapidapi.com/search"
    querystring = {"query": query, "page": "1", "country": "IN", "sort_by": "RELEVANCE"}
    
    try:
        response = requests.get(url, headers=HEADERS, params=querystring)
        response.raise_for_status()
        data = response.json()
        
        products = []
        for item in data.get("data", {}).get("products", [])[:5]: # Take top 5
            # Parse price string to float (e.g. "₹1,895.00" -> 1895.00)
            price_str = item.get("product_price", "0")
            clean_price = "".join(c for c in price_str if c.isdigit() or c == '.')
            price_val = float(clean_price) if clean_price else 0.0
            
            # Skip items above budget if set
            if max_price and price_val > max_price:
                continue
                
            products.append({
                "id": item.get("asin"),
                "product_name": item.get("product_title"),
                "price": price_val,
                "rating": float(item.get("product_star_rating") or 0),
                "reviews_count": item.get("product_num_ratings", 0),
                "seller": "Amazon",
                "url": item.get("product_url"),
                "wireless": "wireless" in item.get("product_title", "").lower()
            })
        
        # Fallback if API returns empty
        if not products:
            logger.warning("No products found from API, using fallback dynamic mock.")
            products.append({
                "id": "MOCK-123",
                "product_name": f"Mocked {query} Pro",
                "price": max_price if max_price else 1000,
                "rating": 4.5,
                "reviews_count": 100,
                "seller": "MockStore",
                "url": "https://amazon.in",
                "wireless": True
            })
            
        return products
    except Exception as e:
        logger.error(f"Search API failed: {e}")
        return []

@tool
def get_product_reviews(product_id: str) -> dict:
    """Fetch product reviews using Real-Time Amazon Data API."""
    logger.info(f"Fetching reviews for product: {product_id}")
    if product_id.startswith("MOCK"):
        return {"reviews": [f"This {product_id} works fine.", "Decent build quality."]}
        
    url = "https://real-time-amazon-data.p.rapidapi.com/product-reviews"
    querystring = {"asin": product_id, "country": "IN", "sort_by": "TOP_REVIEWS"}
    
    try:
        response = requests.get(url, headers=HEADERS, params=querystring)
        response.raise_for_status()
        data = response.json()
        
        reviews = []
        for r in data.get("data", {}).get("reviews", [])[:3]:
            reviews.append(r.get("review_text", ""))
            
        return {"reviews": reviews if reviews else ["No reviews found."]}
    except Exception as e:
        logger.error(f"Review API failed for {product_id}: {e}")
        return {"reviews": ["API Error: Could not fetch reviews."]}

@tool
def get_price_comparison(product_id: str) -> dict:
    """Simulate price comparison."""
    logger.info(f"Fetching price comparison for: {product_id}")
    # The API doesn't have a direct price comparison across sites, so we mock this part
    # based on the idea that Amazon usually has the best price
    return {"best_price": "Check Amazon", "discount": 0, "coupon": None, "marketplace": "Amazon"}

@tool
def get_delivery_estimate(product_id: str) -> dict:
    """Simulate delivery estimate since API doesn't provide exact dates easily."""
    logger.info(f"Fetching delivery estimate for: {product_id}")
    return {"availability": "In Stock", "delivery_days": 2, "shipping_cost": 0}

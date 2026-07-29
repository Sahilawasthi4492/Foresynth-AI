import requests
from config import API_KEY

def fetch_news(category):
    base_url= "https://newsapi.org/v2/everything"
    params = {
        'q': category,
        'language': 'en',
        'sortBy': 'publishedAt',
        'apiKey': API_KEY

    }
    response= requests.get(base_url, params =params)
    data = response.json()
    
    articles = data["articles"]
    return articles
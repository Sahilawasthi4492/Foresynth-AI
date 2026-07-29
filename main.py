from gemini_analyzer import analyze_news
from creator_profile import get_creator_profile
from news_fetcher import fetch_news
profile=get_creator_profile()
category = profile['category']
news = fetch_news(category)
analyze_news(news)
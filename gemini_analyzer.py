from google import genai
from config import GEMINI_API_KEY

# Create Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


def analyze_news(articles, platform, audience, style):

    news_titles = ""

    count = 1

    for article in articles[:10]:
        news_titles += f"{count}. {article['title']}\n"
        count += 1

    prompt = f"""
You are an expert social media strategist.

Platform:
{platform}

Audience:
{audience}

Content Style:
{style}

Analyze these trending headlines.

Generate 10 highly viral content ideas specifically for the selected platform.

For each idea provide:

1. Reel Topic
2. Hook
3. Short Explanation

Trending Headlines:

{news_titles}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt,
    )

    return response.text
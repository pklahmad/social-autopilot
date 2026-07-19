import os
from groq import Groq
from datetime import datetime

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
client = Groq(api_key=GROQ_API_KEY)

def generate_daily_briefing():
    """Generate AI-powered industry briefing using Groq."""
    
    os.makedirs("briefings", exist_ok=True)
    date_str = datetime.now().strftime("%Y-%m-%d")
    filename = f"briefings/{date_str}.md"
    
    prompt = """Generate a daily briefing for social media marketers about AI automation trends.

Include:
1. Top 3 trending topics in AI + social media
2. One contrarian opinion that would spark engagement
3. A data point or statistic
4. A question to ask the audience

Format as markdown with clear sections."""
    
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=800
    )
    
    content = response.choices[0].message.content
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# Daily Briefing - {date_str}\n\n")
        f.write(content)
    
    return filename
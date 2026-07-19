import os
from groq import Groq
from datetime import datetime

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
client = Groq(api_key=GROQ_API_KEY)

def generate_weekly_newsletter(briefing_files):
    """Generate weekly email newsletter from past briefings."""
    
    os.makedirs("newsletters", exist_ok=True)
    date_str = datetime.now().strftime("%Y-%m-%d")
    filename = f"newsletters/newsletter-{date_str}.md"
    
    # Combine past briefings
    combined_content = ""
    for file in briefing_files[-7:]:  # Last 7 days
        if os.path.exists(file):
            with open(file, "r", encoding="utf-8") as f:
                combined_content += f.read() + "\n\n---\n\n"
    
    prompt = f"""Create a weekly email newsletter for subscribers.

PAST WEEK CONTENT:
{combined_content[:3000]}

Requirements:
- Subject line (compelling, under 60 chars)
- Friendly greeting
- 3-5 key takeaways from the week
- One actionable tip
- One question to engage readers
- Sign-off with personality
- Format: Clean markdown, ready to paste into email tool

Write it like you're talking to a friend who wants to grow their social media."""
    
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1200
    )
    
    content = response.choices[0].message.content
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# Weekly Newsletter - {date_str}\n\n")
        f.write(content)
    
    return filename
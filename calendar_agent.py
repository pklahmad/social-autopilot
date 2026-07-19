import os
from groq import Groq
from datetime import datetime, timedelta

GROQ_API_KEY = "gsk-your-actual-groq-key-here"
client = Groq(api_key=GROQ_API_KEY)

def generate_weekly_calendar():
    """Generate content calendar for next week."""
    
    os.makedirs("calendar", exist_ok=True)
    
    # Calculate next week dates
    today = datetime.now()
    next_monday = today + timedelta(days=(7 - today.weekday()))
    
    dates = []
    for i in range(7):
        date = next_monday + timedelta(days=i)
        dates.append(date.strftime("%Y-%m-%d (%A)"))
    
    prompt = f"""Create a content calendar for next week.

DATES:
{chr(10).join(dates)}

Requirements:
- One main topic per day
- Mix of educational, inspirational, and promotional
- Align with current trends in AI and social media
- Include content type (LinkedIn, X, Instagram, etc.)
- Suggest a hook/angle for each day

Format as markdown table or list."""
    
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1000
    )
    
    content = response.choices[0].message.content
    
    week_num = next_monday.isocalendar()[1]
    filename = f"calendar/week-{week_num}.md"
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# Content Calendar - Week {week_num}\n\n")
        f.write(f"Generated: {today.strftime('%Y-%m-%d')}\n\n")
        f.write(content)
    
    return filename
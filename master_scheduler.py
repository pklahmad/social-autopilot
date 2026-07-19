from datetime import datetime, timedelta
import time
import schedule
import os

from research_agent import generate_daily_briefing
from content_drafter import create_content_drafts
from newsletter_agent import generate_weekly_newsletter
from analytics_agent import log_publication, get_weekly_stats, generate_weekly_report
from calendar_agent import generate_weekly_calendar

def job():
    print(f"\n{'='*50}")
    print(f"AI Social Media Autopilot")
    print(f"Running at {datetime.now()}")
    print(f"{'='*50}")

    print("\nStep 1: AI Research")
    briefing = generate_daily_briefing()
    print(f"   Briefing: {briefing}")

    print("\nStep 2: AI Content Creation")
    drafts = create_content_drafts(briefing)
    print(f"   Drafts: {drafts}")

    print("\n" + "="*50)
    print("CONTENT READY FOR MANUAL POSTING!")
    print(f"   LinkedIn:         {drafts}linkedin-post.md")
    print(f"   LinkedIn Image:   {drafts}linkedin-image-prompt.md")
    print(f"   X/Twitter:        {drafts}x-post.md")
    print(f"   Instagram:        {drafts}instagram-post.md")
    print(f"   Instagram Image:  {drafts}instagram-image-prompt.md")
    print(f"   Facebook:         {drafts}facebook-post.md")
    print(f"   YouTube Script:   {drafts}youtube-script.md")
    print("="*50)

    # Log content for analytics
    print("\n   Logging content for analytics...")
    date_str = datetime.now().strftime("%Y-%m-%d")
    drafts_path = f"drafts/{date_str}/"
    
    platforms = {
        "LinkedIn": "linkedin-post.md",
        "X/Twitter": "x-post.md",
        "Instagram": "instagram-post.md",
        "Facebook": "facebook-post.md",
        "YouTube": "youtube-script.md"
    }
    
    for platform, filename in platforms.items():
        file_path = f"{drafts_path}{filename}"
        if os.path.exists(file_path):
            log_publication(platform, file_path, published=False)
            print(f"   Logged: {platform}")

    # Weekly Report (Mondays)
    if datetime.now().weekday() == 0:
        print("\n   Generating weekly analytics report...")
        report = generate_weekly_report()
        print(f"   Report: {report}")
    
        # Weekly Content Calendar (Sundays)
    if datetime.now().weekday() == 6:
        print("\n   Generating weekly content calendar...")
        calendar = generate_weekly_calendar()
        print(f"   Calendar: {calendar}")

    # Weekly Newsletter (Sundays)
    if datetime.now().weekday() == 6:
        print("\n   Generating weekly newsletter...")
        briefing_files = [f"briefings/{(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d')}.md" 
                         for i in range(7)]
        newsletter = generate_weekly_newsletter(briefing_files)
        print(f"   Newsletter: {newsletter}")

# Run now
job()

# Schedule daily
schedule.every().day.at("06:00").do(job)

print("\nScheduled for 6:00 AM daily")
print("Press Ctrl+C to stop")

try:
    while True:
        schedule.run_pending()
        time.sleep(60)
except KeyboardInterrupt:
    print("\n🛑 Autopilot stopped by user")
    print("See you tomorrow at 6:00 AM!")
    import sys
    sys.exit(0)
import json
import sys
from datetime import datetime

def mark_published(platform, date_str=None):
    """Mark a platform as published."""
    
    if not date_str:
        date_str = datetime.now().strftime("%Y-%m-%d")
    
    log_file = "analytics/publication_log.json"
    
    with open(log_file, "r", encoding="utf-8") as f:
        logs = json.load(f)
    
    updated = False
    for entry in logs:
        if entry["date"] == date_str and entry["platform"].lower() == platform.lower():
            entry["published"] = True
            updated = True
            print(f"✅ Marked {platform} as published for {date_str}")
    
    if not updated:
        print(f"⚠️ No entry found for {platform} on {date_str}")
        return
    
    with open(log_file, "w", encoding="utf-8") as f:
        json.dump(logs, f, indent=2)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python mark_published.py <platform> [date]")
        print("Example: python mark_published.py LinkedIn")
        print("Example: python mark_published.py Instagram 2026-07-18")
        sys.exit(1)
    
    platform = sys.argv[1]
    date_str = sys.argv[2] if len(sys.argv) > 2 else None
    
    mark_published(platform, date_str)
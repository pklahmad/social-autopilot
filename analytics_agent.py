import os
import json
from datetime import datetime

def log_publication(platform, post_file, published=True):
    """Log when you publish a post."""
    
    os.makedirs("analytics", exist_ok=True)
    
    log_entry = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "time": datetime.now().strftime("%H:%M:%S"),
        "platform": platform,
        "file": post_file,
        "published": published,
        "week": datetime.now().isocalendar()[1]
    }
    
    # Append to log file
    log_file = "analytics/publication_log.json"
    
    if os.path.exists(log_file):
        with open(log_file, "r", encoding="utf-8") as f:
            logs = json.load(f)
    else:
        logs = []
    
    logs.append(log_entry)
    
    with open(log_file, "w", encoding="utf-8") as f:
        json.dump(logs, f, indent=2)
    
    return log_entry

def get_weekly_stats():
    """Get publication stats for current week."""
    
    log_file = "analytics/publication_log.json"
    
    if not os.path.exists(log_file):
        return {"message": "No data yet"}
    
    with open(log_file, "r", encoding="utf-8") as f:
        logs = json.load(f)
    
    current_week = datetime.now().isocalendar()[1]
    weekly_logs = [l for l in logs if l["week"] == current_week]
    
    stats = {
        "week": current_week,
        "total_posts": len(weekly_logs),
        "by_platform": {},
        "days_active": len(set(l["date"] for l in weekly_logs))
    }
    
    for log in weekly_logs:
        platform = log["platform"]
        stats["by_platform"][platform] = stats["by_platform"].get(platform, 0) + 1
    
    return stats

def generate_weekly_report():
    """Generate a weekly performance report."""
    
    stats = get_weekly_stats()
    
    report = f"""# Weekly Analytics Report

Week: {stats.get('week', 'N/A')}
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Summary
- Total Posts: {stats.get('total_posts', 0)}
- Days Active: {stats.get('days_active', 0)}
- Platforms Used: {len(stats.get('by_platform', {}))}

## By Platform
"""
    
    for platform, count in stats.get("by_platform", {}).items():
        report += f"- {platform}: {count} posts\n"
    
    report += """
## Notes
- Track engagement manually in each platform
- Compare week-over-week growth
- Identify best performing content types
"""
    
    os.makedirs("analytics", exist_ok=True)
    filename = f"analytics/report-week-{stats.get('week', '00')}.md"
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report)
    
    return filename
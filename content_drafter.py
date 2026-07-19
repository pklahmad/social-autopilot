import os
from groq import Groq
from datetime import datetime

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
client = Groq(api_key=GROQ_API_KEY)

def generate_image_prompt(content: str, platform: str):
    """Generate an image prompt based on post content."""
    
    prompt = f"""Based on this {platform} post, write a detailed image generation prompt:

{content[:500]}

Create a prompt for DALL-E that:
- Describes a visually striking image
- Matches the post's theme and tone
- Includes style (modern, professional, vibrant, etc.)
- Is under 400 characters

Just output the prompt, nothing else."""
    
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=200
    )
    
    return response.choices[0].message.content.strip()

def create_content_drafts(briefing_file):
    """Generate AI-powered content for LinkedIn, X, Instagram, and Facebook using Groq."""
    
    os.makedirs("drafts", exist_ok=True)
    date_str = datetime.now().strftime("%Y-%m-%d")
    os.makedirs(f"drafts/{date_str}", exist_ok=True)
    
    # Read briefing
    with open(briefing_file, "r", encoding="utf-8") as f:
        briefing = f.read()
    
    # LinkedIn
    linkedin_prompt = f"""Based on this briefing, write a LinkedIn post:

{briefing}

Requirements:
- Professional but conversational tone
- 3-5 short paragraphs
- Hook in first 2 lines
- End with a question
- 3-5 hashtags at bottom
- No emojis"""
    
    linkedin_response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": linkedin_prompt}],
        max_tokens=600
    )
    
    with open(f"drafts/{date_str}/linkedin-post.md", "w", encoding="utf-8") as f:
        f.write(linkedin_response.choices[0].message.content)
    
    # X/Twitter
    twitter_prompt = f"""Based on this briefing, write a Twitter/X thread:

{briefing}

Requirements:
- 5-7 tweets
- First tweet is the hook (under 280 chars)
- Each tweet under 280 chars
- Number tweets: 1/7, 2/7, etc.
- Strong opinion, contrarian take
- End with CTA"""
    
    twitter_response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": twitter_prompt}],
        max_tokens=800
    )
    
    with open(f"drafts/{date_str}/x-post.md", "w", encoding="utf-8") as f:
        f.write(twitter_response.choices[0].message.content)
    
    # Instagram
    instagram_prompt = f"""Based on this briefing, write an Instagram caption:

{briefing}

Requirements:
- Hook line at top (attention-grabbing)
- 2-4 paragraph caption
- Include a story or tip
- Use emojis as bullet points
- Add 3-5 hashtags
- Include a question to drive comments
- Casual, inspiring, visual tone"""
    
    instagram_response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": instagram_prompt}],
        max_tokens=600
    )
    
    with open(f"drafts/{date_str}/instagram-post.md", "w", encoding="utf-8") as f:
        f.write(instagram_response.choices[0].message.content)
    
    # Facebook
    facebook_prompt = f"""Based on this briefing, write a Facebook post:

{briefing}

Requirements:
- Conversational opening
- Story or tip in the middle
- Question at the end to spark discussion
- Use emojis sparingly
- Friendly, community-oriented tone
- 2-4 paragraphs"""
    
    facebook_response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": facebook_prompt}],
        max_tokens=600
    )
    
    with open(f"drafts/{date_str}/facebook-post.md", "w", encoding="utf-8") as f:
        f.write(facebook_response.choices[0].message.content)
    
    # Generate image prompts
    print("\n   Generating image prompts...")
    
    # Instagram image
    instagram_content = instagram_response.choices[0].message.content
    instagram_image_prompt = generate_image_prompt(instagram_content, "Instagram")
    
    with open(f"drafts/{date_str}/instagram-image-prompt.md", "w", encoding="utf-8") as f:
        f.write(f"# Instagram Image Prompt\n\n")
        f.write(instagram_image_prompt)
    
    # LinkedIn image
    linkedin_content = linkedin_response.choices[0].message.content
    linkedin_image_prompt = generate_image_prompt(linkedin_content, "LinkedIn")
    
    with open(f"drafts/{date_str}/linkedin-image-prompt.md", "w", encoding="utf-8") as f:
        f.write(f"# LinkedIn Image Prompt\n\n")
        f.write(linkedin_image_prompt)
    
    print("   Image prompts generated!")

        # YouTube Script
    print("   Generating YouTube script...")
    
    youtube_prompt = f"""Based on this briefing, write a YouTube video script:

{briefing}

Requirements:
- 8-10 minute video (1200-1500 words)
- Hook in first 30 seconds
- 3-5 main sections with timestamps
- Include B-roll suggestions
- Call to action: subscribe + comment
- Conversational, energetic, educational tone
- Format: [HOOK], [SECTION 1 - 0:00-2:00], etc."""

    youtube_response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": youtube_prompt}],
        max_tokens=1500
    )
    
    with open(f"drafts/{date_str}/youtube-script.md", "w", encoding="utf-8") as f:
        f.write(youtube_response.choices[0].message.content)
    
    print("   YouTube script generated!")
    
    return f"drafts/{date_str}/"
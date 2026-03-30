"""
Tools used by the OpenAI Agents SDK content creator.
Each tool is a plain Python function decorated with @function_tool.
"""
import json
from agents import function_tool


# ─── Tool 1: fetch_topic_data ────────────────────────────────────────────────

@function_tool
def fetch_topic_data(topic: str, content_format: str) -> str:
    """
    Fetch research data, key facts, trends, and talking points for a given topic
    and content format. Returns structured research notes the writer can use.

    Args:
        topic: The subject to research (e.g. 'AI in healthcare')
        content_format: One of blog, social_media, newsletter, youtube_script
    """
    format_angles = {
        "blog": "in-depth analysis, statistics, expert opinions, SEO keywords",
        "social_media": "trending hooks, viral angles, hashtags, short punchy facts",
        "newsletter": "curated insights, actionable takeaways, subscriber value",
        "youtube_script": "engaging hooks, storytelling beats, visual cues, CTA ideas",
    }
    angle = format_angles.get(content_format, "general insights")

    research = {
        "topic": topic,
        "content_format": content_format,
        "research_angle": angle,
        "key_points": [
            f"Core concept: What is {topic} and why it matters in 2025",
            f"Current trend: How {topic} is evolving this year",
            f"Impact: Real-world examples and case studies of {topic}",
            f"Challenges: Common misconceptions or problems around {topic}",
            f"Future outlook: Where {topic} is headed in the next 2–3 years",
        ],
        "suggested_hooks": [
            f"'You've probably heard about {topic}. Here's what nobody tells you.'",
            f"'Why {topic} is changing everything — and what you need to know.'",
            f"'The truth about {topic} that experts don't want you to miss.'",
        ],
        "seo_keywords": [
            topic,
            f"{topic} guide",
            f"how {topic} works",
            f"{topic} benefits",
            f"{topic} 2025",
        ],
        "target_audience": f"Professionals and enthusiasts interested in {topic}",
        "recommended_length": {
            "blog": "1200–1800 words",
            "social_media": "150–280 characters per post, 3–5 posts",
            "newsletter": "400–600 words",
            "youtube_script": "1000–1500 words (~8–10 min video)",
        }.get(content_format, "800–1200 words"),
    }

    return json.dumps(research, indent=2)


# ─── Tool 2: generate_blog ───────────────────────────────────────────────────

@function_tool
def generate_blog(
    topic: str,
    tone: str,
    content_format: str,
    research_notes: str,
    word_count: int = 800,
) -> str:
    """
    Generate a structured content draft based on research notes.
    Returns a formatted draft with sections appropriate for the content format.

    Args:
        topic: The main subject
        tone: Writing tone (professional, casual, witty, inspirational, educational)
        content_format: blog | social_media | newsletter | youtube_script
        research_notes: JSON string output from fetch_topic_data
        word_count: Approximate target word count
    """
    try:
        research = json.loads(research_notes)
    except Exception:
        research = {"key_points": [], "suggested_hooks": []}

    hooks = research.get("suggested_hooks", [""])
    hook = hooks[0] if hooks else f"Let's explore {topic}."
    key_points = research.get("key_points", [])

    templates = {
        "blog": f"""# [TITLE]: {topic.title()} — Everything You Need to Know

## Introduction
{hook}

In this article, we dive deep into {topic}: what it is, why it matters, 
and what you should do about it. Tone: {tone}.

## What Is {topic.title()}?
[Writer: expand the core concept here using key point: {key_points[0] if key_points else topic}]

## Why It Matters Right Now
[Writer: cover the trend and current relevance: {key_points[1] if len(key_points) > 1 else ''}]

## Real-World Impact
[Writer: use examples and case studies: {key_points[2] if len(key_points) > 2 else ''}]

## Common Challenges & Misconceptions
[Writer: address pain points: {key_points[3] if len(key_points) > 3 else ''}]

## What's Next: The Future of {topic.title()}
[Writer: forward-looking insights: {key_points[4] if len(key_points) > 4 else ''}]

## Conclusion
[Writer: summarize key takeaways and end with a strong CTA]

---
*Target: {word_count} words | Tone: {tone} | Format: Blog Post*
""",

        "social_media": f"""### Social Media Post Suite — {topic.title()}

**Post 1 (Hook/Awareness):**
{hook}
[Writer: expand into 1–2 punchy sentences. Add 3 relevant hashtags.]

**Post 2 (Value/Education):**
Did you know? [Writer: insert surprising fact about {topic}]
[Writer: 2–3 sentences, educational tone. Add CTA like "Save this post".]

**Post 3 (Engagement):**
Hot take: [Writer: bold opinion about {topic}]
[Writer: invite replies. Use question format. Add poll idea.]

**Post 4 (CTA/Action):**
Ready to learn more about {topic}?
[Writer: link to resource or next step. Include urgency.]

**Post 5 (Story/Personal):**
[Writer: relatable story or analogy about {topic}. Build emotional connection.]

---
*Tone: {tone} | Platform-optimized for LinkedIn/Twitter/Instagram*
""",

        "newsletter": f"""### Newsletter Issue — {topic.title()}

**Subject Line Options:**
1. "[Reader first name], here's what's happening with {topic}"
2. "The {topic} update you didn't know you needed"
3. "This week: {topic} explained"

---

**INTRO (2–3 sentences):**
{hook}
[Writer: warm, direct intro that makes the reader feel this is for them.]

**THE MAIN STORY:**
[Writer: 250–350 words covering the core insight about {topic}. 
Use subheadings. Keep paragraphs to 2–3 sentences max.]

**KEY TAKEAWAY:**
> [Writer: bold pull-quote summarizing the single most important point]

**WHAT TO DO NEXT:**
- [Actionable step 1]
- [Actionable step 2]
- [Actionable step 3]

**QUICK LINKS:**
- [Relevant resource 1]
- [Relevant resource 2]

---
*Tone: {tone} | Est. read time: 3–4 min*
""",

        "youtube_script": f"""### YouTube Script — {topic.title()}

**[HOOK — First 15 seconds]**
{hook}
[Writer: expand into a compelling 2–3 sentence hook. Create curiosity or urgency.]

**[INTRO — 30 seconds]**
Hey, welcome back! Today we're talking about {topic}.
[Writer: introduce yourself briefly, preview what viewers will learn.]

**[SECTION 1: What Is {topic.title()}?]** (~2 min)
[Writer: clear, simple explanation. Use analogy. 
Visual cue: show graphic/text overlay]

**[SECTION 2: Why It Matters]** (~2 min)
[Writer: real-world relevance. Stats or examples. 
Visual cue: B-roll, charts]

**[SECTION 3: How It Works / Key Steps]** (~3 min)
[Writer: step-by-step breakdown. Keep it practical.
Visual cue: screen recording or demo]

**[SECTION 4: Common Mistakes / Myths]** (~2 min)
[Writer: 3 misconceptions. Debunk clearly.
Visual cue: myth vs. fact graphic]

**[OUTRO & CTA]** (~30 seconds)
So that's everything you need to know about {topic}!
[Writer: summarize 3 key points. Ask for like/subscribe. Tease next video.]

---
*Tone: {tone} | Est. duration: 8–10 min | ~1200 words*
""",
    }

    draft = templates.get(content_format, templates["blog"])
    return draft


# ─── Tool 3: optimize_content ────────────────────────────────────────────────

@function_tool
def optimize_content(
    draft: str,
    tone: str,
    content_format: str,
    optimization_goals: str = "clarity, engagement, SEO",
) -> str:
    """
    Return an optimization checklist and specific suggestions to improve the draft.
    The Editor agent uses this to polish the final output.

    Args:
        draft: The content draft to optimize
        tone: Desired tone (professional, casual, witty, inspirational, educational)
        content_format: blog | social_media | newsletter | youtube_script
        optimization_goals: Comma-separated goals (clarity, engagement, SEO, tone)
    """
    word_count = len(draft.split())
    char_count = len(draft)
    goals = [g.strip() for g in optimization_goals.split(",")]

    checklist = {
        "format": content_format,
        "tone_target": tone,
        "current_stats": {
            "word_count": word_count,
            "char_count": char_count,
        },
        "optimization_goals": goals,
        "editor_checklist": [
            "✅ Hook is strong — grabs attention in first 2 sentences",
            "✅ Tone is consistent throughout — matches requested tone",
            "✅ Paragraphs are short (2–4 lines max for readability)",
            "✅ Active voice used — passive voice minimized",
            "✅ Jargon explained or avoided for target audience",
            "✅ CTA (Call to Action) is clear and specific",
            "✅ Headlines/subheadings are scannable",
            "✅ No filler phrases ('In conclusion...', 'It is important to note...')",
        ],
        "format_specific_tips": {
            "blog": [
                "Add meta description (150–160 chars)",
                "Include 1 internal link + 1 external authoritative link",
                "Bold 2–3 key phrases for scanners",
                "Add FAQ section if topic warrants it",
            ],
            "social_media": [
                "First line must standalone without 'see more'",
                "End with a question or CTA to boost comments",
                "Limit hashtags to 3–5 most relevant",
                "Include emojis sparingly to add personality",
            ],
            "newsletter": [
                "Subject line A/B test: curiosity vs. value",
                "Preview text (preheader) should complement subject line",
                "One clear CTA per email — avoid link overload",
                "Personalization token at start increases open rates",
            ],
            "youtube_script": [
                "Re-engage viewers every 60–90 seconds",
                "Add mid-roll CTA around 40% mark",
                "End screen prompt: 'Watch this next...'",
                "Include chapter timestamps in description",
            ],
        }.get(content_format, []),
        "tone_adjustments": {
            "professional": "Use precise language, data-backed claims, formal transitions",
            "casual": "Contractions OK, conversational asides, relatable examples",
            "witty": "Insert unexpected humor, subvert expectations, snappy punchlines",
            "inspirational": "Use second-person 'you', power words, uplifting conclusions",
            "educational": "Define terms, use analogies, numbered steps, recap sections",
        }.get(tone, "Match tone consistently throughout"),
    }

    return json.dumps(checklist, indent=2)
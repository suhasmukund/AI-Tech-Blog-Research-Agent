import json
import re
from fetcher import get_latest_blogs
from llm import ask_llm

def parse_intent(user_query):
    prompt = f"""From the request below, return ONLY a JSON object, no other text:
{{"topic": "ai" or "ml" or "cloud", "days": <number of days>}}
Use days=1 for "today", 7 for "this week", 30 for "this month". Default to 7 if unclear.

Request: {user_query}"""
    raw = ask_llm(prompt)
    match = re.search(r"\{.*\}", raw, re.DOTALL)  # grab the JSON even if the model adds extra text
    try:
        intent = json.loads(match.group(0))
        topic = intent.get("topic", "ai")
        days = int(intent.get("days", 7))
    except Exception:
        topic, days = "ai", 7  # safe fallback
    return topic, days

def run_agent(user_query):
    topic, days = parse_intent(user_query)
    print(f"[Searching: topic={topic}, days={days}]")

    blogs = get_latest_blogs(topic, days)
    if not blogs:
        return "No matching blogs found for that period. Try asking for a longer range, like 'this week'."

    context = "\n\n".join(
        f"[{b['source']}] {b['title']}\n{b['summary']}\n{b['link']}" for b in blogs
    )
    digest_prompt = f"""You are a tech blog digest assistant.
Using ONLY the posts below, write a digest grouped by source.
For each post: a 2-line summary, why it matters, and the link.
Skip any post that is not really about {topic.upper()}.
End with 3 key takeaways.

Posts:
{context}"""
    return ask_llm(digest_prompt, max_tokens=2000)

if __name__ == "__main__":
    q = input("Ask: ")
    print("\n" + run_agent(q))
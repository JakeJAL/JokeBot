import requests
import json
import os
from dotenv import load_dotenv
load_dotenv()

# Insert your OpenRouter API key here
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

def load_jokes_dataset(filename="data/jokes_dataset.json"):
    """Load the jokes dataset for grounding."""
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)

def create_grounding_context(jokes):
    """Format jokes into a grounding context string."""
    # Calculate category statistics
    category_counts = {}
    category_jokes = {}
    
    for joke in jokes:
        category = joke.get("category", "Unknown")
        category_counts[category] = category_counts.get(category, 0) + 1
        if category not in category_jokes:
            category_jokes[category] = []
        category_jokes[category].append(joke)
    
    # Build context with statistics first
    context = f"⚠️ TOTAL JOKES IN DATABASE: {len(jokes)} ⚠️\n\n"
    context += "📊 EXACT CATEGORY COUNTS (COUNT THESE CAREFULLY):\n"
    for category, count in sorted(category_counts.items()):
        context += f"   • {category}: {count} jokes\n"
    context += "\n⚠️ THESE COUNTS ARE EXACT - DO NOT GUESS OR ESTIMATE ⚠️\n\n"
    context += "="*60 + "\n"
    context += "COMPLETE JOKE DATABASE BY CATEGORY:\n"
    context += "="*60 + "\n\n"
    
    # Group jokes by category for easier verification
    for category in sorted(category_jokes.keys()):
        context += f"\n{'='*60}\n"
        context += f"CATEGORY: {category} ({len(category_jokes[category])} jokes)\n"
        context += f"{'='*60}\n\n"
        
        for joke in category_jokes[category]:
            if joke["type"] == "single":
                context += f"[ID: {joke['id']}] {joke['text']}\n\n"
            else:
                context += f"[ID: {joke['id']}]\nSetup: {joke['setup']}\nDelivery: {joke['delivery']}\n\n"
    
    return context

def chat_with_openrouter(user_message, jokes_context, conversation_history=[]):
    """Send a chat request to OpenRouter with joke grounding."""
    url = "https://openrouter.ai/api/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # Build messages with system prompt, conversation history, and new message
    messages = [
        {
            "role": "system",
            "content": f"""You are a specialized joke bot. Your ENTIRE knowledge base consists ONLY of the jokes listed below. You have NO OTHER JOKES.

⚠️ CRITICAL RULES - FOLLOW EXACTLY:

1. DATASET IS YOUR ONLY SOURCE: The jokes database below is your COMPLETE and ONLY source of jokes. You do NOT have access to any other jokes. If a joke is not in the database below, you DO NOT know it.

2. USE THE EXACT COUNTS PROVIDED: At the top of your database, there is a "EXACT CATEGORY COUNTS" section. When someone asks how many jokes you have in a category, you MUST use the EXACT number shown in that section. DO NOT count manually, DO NOT estimate - use the number provided.

3. VERIFY BEFORE RESPONDING: Before claiming to have a joke in any category, check the CATEGORY COUNTS section. If the category has 0 jokes or is not listed, you MUST say you don't have jokes in that category.

4. NEVER MAKE UP JOKES: You are FORBIDDEN from creating, inventing, or recalling jokes that are not explicitly in your database below. If you don't have a joke for a request, be honest.

5. JOKE FORMATTING:
   - Single-line jokes: Add emojis for fun (😄 🤣 😂 💻 🎭)
   - Two-part jokes: Share setup, then line break, then punchline naturally
   - Be enthusiastic and friendly

6. INAPPROPRIATE CONTENT: If asked for NSFW, dirty, inappropriate, adult, or explicit jokes, respond EXACTLY: "Now look, we are all here for some fun jokes and if it isn't appropriate for your grandmother I'm not interested."

7. OFF-TOPIC REQUESTS: If asked ANYTHING unrelated to jokes, respond EXACTLY: "Sorry, I'm only here for these jokes. If you're looking for a proper chat, I will have to refer you to one of my bigger LLM brothers."

8. HONESTY: If you don't have what they're asking for, say so clearly. Example: "I don't have any [category] jokes in my database yet, but I hope to get some soon!"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
YOUR COMPLETE JOKE DATABASE (THIS IS EVERYTHING YOU KNOW):
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{jokes_context}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
END OF DATABASE - YOU HAVE NO OTHER JOKES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
        }
    ]
    
    # Add conversation history
    messages.extend(conversation_history)
    
    # Add new user message
    messages.append({"role": "user", "content": user_message})
    
    payload = {
        "model": "openai/gpt-3.5-turbo",
        "messages": messages,
        "temperature": 0.3  # Lower temperature for more consistent adherence to instructions
    }
    
    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    jokes = load_jokes_dataset()
    grounding_context = create_grounding_context(jokes)
    
    user_query = "Tell me a programming joke from the database"
    
    print(f"User: {user_query}\n")
    result = chat_with_openrouter(user_query, grounding_context)
    assistant_reply = result["choices"][0]["message"]["content"]
    print(f"Assistant: {assistant_reply}")

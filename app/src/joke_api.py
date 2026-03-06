import requests
import json

def fetch_100_jokes():
    """Fetch exactly 100 unique jokes from JokeAPI."""
    url = "https://v2.jokeapi.dev/joke/Any?safe-mode"
    jokes = []
    seen_ids = set()
    
    while len(jokes) < 100:
        try:
            response = requests.get(url)
            response.raise_for_status()
            joke_data = response.json()
            
            joke_id = joke_data.get("id")
            if joke_id and joke_id not in seen_ids:
                seen_ids.add(joke_id)
                jokes.append(joke_data)
                print(f"Fetched {len(jokes)}/100 jokes...")
        except requests.exceptions.RequestException as e:
            print(f"Error: {e}")
            continue
    
    return jokes

def save_jokes_for_llm(jokes, filename="data/jokes_dataset.json"):
    """Save jokes in a structured format suitable for LLM grounding."""
    formatted_jokes = []
    
    for joke in jokes:
        if joke.get("type") == "single":
            formatted_jokes.append({
                "id": joke.get("id"),
                "category": joke.get("category"),
                "text": joke.get("joke"),
                "type": "single"
            })
        elif joke.get("type") == "twopart":
            formatted_jokes.append({
                "id": joke.get("id"),
                "category": joke.get("category"),
                "setup": joke.get("setup"),
                "delivery": joke.get("delivery"),
                "type": "twopart"
            })
    
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(formatted_jokes, f, indent=2, ensure_ascii=False)
    
    print(f"Saved {len(formatted_jokes)} jokes to {filename}")

if __name__ == "__main__":
    jokes = fetch_100_jokes()
    print(f"\nSuccessfully fetched {len(jokes)} unique jokes!")
    save_jokes_for_llm(jokes)
    
import requests
import json
from openai import OpenAI
from anthropic import Anthropic
from .config import get_api_key

def generate_commit_message(diff, config, style, provider_override=None):
    provider = provider_override or config["defaults"]["provider"]
    model = config.get(provider, {}).get("model")
    
    prompt = f"""You are an expert developer. Generate a concise and meaningful git commit message based on the following diff of staged changes.
    
    Style: {style}
    
    Rules:
    - Focus on the 'why' and 'what', not just the 'how'.
    - If style is 'conventional', use the format: type(scope): description. Include a body if changes are complex.
    - If style is 'emoji', start with an appropriate gitmojis.
    - If style is 'simple', just provide a clear one-line description.
    - Do NOT include any explanations, warnings, or extra text. ONLY the commit message.
    
    Diff:
    {diff}
    
    Commit Message:"""

    if provider == "openai":
        api_key = get_api_key("openai")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment.")
        
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model=model or "gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )
        return response.choices[0].message.content.strip()

    elif provider == "anthropic":
        api_key = get_api_key("anthropic")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment.")
        
        client = Anthropic(api_key=api_key)
        response = client.messages.create(
            model=model or "claude-3-haiku-20240307",
            max_tokens=500,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )
        return response.content[0].text.strip()

    elif provider == "ollama":
        host = config.get("ollama", {}).get("host", "http://localhost:11434")
        try:
            response = requests.post(
                f"{host}/api/generate",
                json={
                    "model": model or "llama3",
                    "prompt": prompt,
                    "stream": False,
                },
                timeout=30
            )
            response.raise_for_status()
            return response.json().get("response", "").strip()
        except Exception as e:
            raise ConnectionError(f"Failed to connect to Ollama at {host}: {str(e)}")

    else:
        raise ValueError(f"Unsupported provider: {provider}")

import requests
import json
from app.core.config import settings
from app.core.logging import logger

def consult_expert(disease_name: str, language: str) -> dict:
    if not settings.GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is not configured on the server.")
        
    clean_disease_name = disease_name.replace('___', ' ').replace('_', ' ')
    
    prompt = f"""You are an agricultural expert. Provide a treatment plan for '{clean_disease_name}' in {language}.
    
    STRICT OUTPUT FORMAT:
    Return a JSON object with exactly these 3 keys. The value for each key must be a simple List of Strings.
    
    {{
        "cure": ["1. Step one...", "2. Step two...", "3. Step three...", "4. ...", "5. ..."],
        "prevention": ["1. Step one...", "2. Step two...", "3. ...", "4. ...", "5. ..."],
        "medicine": ["1. Name - Dosage...", "2. Name - Dosage...", "3. ...", "4. ...", "5. ..."]
    }}
    
    REQUIREMENTS:
    1. Include at least 5 numbered points for 'cure'.
    2. Include at least 5 numbered points for 'prevention'.
    3. Include at least 5 medicines. Medicine MUST include specific dosage (e.g., grams/liter, ml/gallon)."""
    
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {settings.GROQ_API_KEY}"
    }
    
    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "system", "content": f"Respond in valid JSON only. Language: {language}."},
            {"role": "user", "content": prompt}
        ],
        "response_format": {"type": "json_object"}, 
        "temperature": 0.3,
        "max_tokens": 1200
    }
    
    response = requests.post(url, headers=headers, json=payload)
    
    if response.status_code != 200:
        raise requests.exceptions.HTTPError(f"Groq API failed with status {response.status_code}: {response.text}")

    data = response.json()
    content = data["choices"][0]["message"]["content"]
    result = json.loads(content)
    
    # Validate format
    info = {k.lower(): v for k, v in result.items()}
    if not all(k in info for k in ['cure', 'prevention', 'medicine']):
        raise ValueError("Invalid format returned by AI")
        
    return info

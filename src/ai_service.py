import os
import json
from typing import List, Dict, Any
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class AIService:
    def __init__(self):
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            print("Warning: OPENROUTER_API_KEY not found in environment variables.")
            
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
            default_headers={
                "HTTP-Referer": "https://github.com/your-repo", # Optional
                "X-Title": "Kurdish Naming Standardization", # Optional
            }
        )

    def validate_batch(self, names: List[str]) -> Dict[str, Any]:
        """
        Sends a batch of names to the AI to check if they are valid names.
        Returns a dictionary where keys are the names and values are details (is_valid, confidence).
        """
        if not names:
            return {}

        prompt = f"""
        You are a linguistic expert in Kurdish, Arabic, and English names.
        Analyze the following list of strings. For each string, determine if it is a valid person's name.
        Ignore garbage, random numbers, or sentences.
        
        List: {json.dumps(names, ensure_ascii=False)}
        
        Return ONLY a JSON object where the key is the input string and the value is an object with:
        - "is_valid": boolean
        - "confidence": float (0.0 to 1.0)
        - "suggested_script": "en", "ar", or "ku"
        """

        try:
            response = self.client.chat.completions.create(
                model="openai/gpt-4o", # Or any other model on OpenRouter
                messages=[
                    {"role": "system", "content": "You are a helpful data cleaning assistant. Output valid JSON only."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )
            
            content = response.choices[0].message.content
            return json.loads(content)
        except Exception as e:
            print(f"AI Error: {e}")
            # Fallback: assume all are valid or handle error appropriately
            return {name: {"is_valid": False, "confidence": 0.0, "error": str(e)} for name in names}

# Singleton instance
ai_service = AIService()

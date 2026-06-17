import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class AIEngine:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.client = None
        self.is_online = False
        
        if self.api_key and self.api_key.strip():
            try:
                self.client = OpenAI(api_key=self.api_key)
                # Basic check can be done here if needed, but we'll assume valid for now
                self.is_online = True
            except Exception:
                self.is_online = False
    
    def get_completion(self, prompt, system_prompt="You are a helpful career mentor."):
        if not self.is_online:
            return None
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"Error in OpenAI completion: {e}")
            return None

    def get_embeddings(self, text):
        if not self.is_online:
            return None
        try:
            response = self.client.embeddings.create(
                input=[text],
                model="text-embedding-3-small"
            )
            return response.data[0].embedding
        except Exception as e:
            print(f"Error in OpenAI embeddings: {e}")
            return None

ai_engine = AIEngine()

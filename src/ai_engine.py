import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class AIEngine:

    def __init__(self):

        self.api_key = os.getenv("GEMINI_API_KEY")

        self.is_online = False

        if self.api_key:

            try:
                genai.configure(
                    api_key=self.api_key
                )

                self.model = genai.GenerativeModel(
                    "gemini-2.5-flash"
                )

                self.is_online = True

            except:
                self.is_online = False

    def get_completion(
        self,
        prompt,
        system_prompt=""
    ):

        if not self.is_online:
            return None

        try:

            response = self.model.generate_content(
                f"{system_prompt}\n\n{prompt}"
            )

            return response.text

        except Exception as e:
            return f"ERROR: {str(e)}"

ai_engine = AIEngine()

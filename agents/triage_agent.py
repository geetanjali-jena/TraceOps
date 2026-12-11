import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def classify_incident(incident):
    prompt = f"""
    You are a software incident triage expert.
    Analyse this incident: {incident}
    Classify its priority as exactly one of: CRITICAL, HIGH, LOW.
    Return only the priority.
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )
            return response.text.strip().upper()

        except Exception:
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)
import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def identify_root_cause(investigation):

    prompt = f"""
    You are a software root cause analysis expert.

    Analyse this investigation: {investigation}

    Identify:
    1. The most likely root cause.
    2. Your confidence: HIGH, MEDIUM, or LOW.
    3. The reasoning behind your conclusion.

    Do not invent evidence.
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            return {
                "root_cause": response.text,
                "confidence": "AI assessed",
                "reason": "Generated using Gemini AI."
            }

        except Exception:
            if attempt == 2:
                raise

            time.sleep(2 ** attempt)
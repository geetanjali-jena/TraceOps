import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def suggest_resolution(root_cause):

    prompt = f"""
    You are a software incident resolution expert.

    Based on this root cause: {root_cause}

    Suggest:
    1. A practical solution.
    2. A safe action to resolve the incident.
    3. Whether human approval is required.

    Never execute any action. Only recommend solutions.
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            return {
                "suggested_solution": response.text,
                "recommended_action": "MANUAL_REVIEW",
                "approval_required": True
            }

        except Exception:
            if attempt == 2:
                raise

            time.sleep(2 ** attempt)
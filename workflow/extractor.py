import json
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def extract_information(text):

    prompt = f"""
Return ONLY valid STRICT JSON.

RULES:
- Must be valid JSON (RFC compliant)
- Must start with {{
- Must end with }}
- No markdown
- No explanation
- No trailing commas
- Every key must have a value
- If unknown, use "" or 0

SCHEMA:
{{
  "customer_name": "",
  "company": "",
  "invoice_id": "",
  "amount": 0,
  "customer_id": "",
  "payment_reference": "",
  "email": ""
}}

INPUT:
{text}
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0,
            max_tokens=500
        )

        content = response.choices[0].message.content

        if not content:
            return {"error": "Empty response from model"}

        # clean markdown if any
        content = content.strip()
        content = content.replace("```json", "").replace("```", "")

        # extract JSON safely
        start = content.find("{")
        end = content.rfind("}")

        if start == -1 or end == -1:
            return {
                "error": "No JSON found",
                "raw": content
            }

        json_str = content[start:end + 1]

        try:
            return json.loads(json_str)
        except json.JSONDecodeError:
            return {
                "error": "Invalid JSON format",
                "raw": json_str
            }

    except Exception as e:
        return {
            "error": str(e)
        }
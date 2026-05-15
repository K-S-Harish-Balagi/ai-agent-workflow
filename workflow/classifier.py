from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def classify_request(text):

    prompt = f"""
    Classify this business request:

    Categories:
    - Refund Request
    - Support Issue
    - Contract Review
    - Invoice Query
    - Technical Problem
    - General Inquiry

    Request:
    {text}

    Return only category name.
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()
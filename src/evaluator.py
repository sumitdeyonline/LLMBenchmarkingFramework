import random
from openai import OpenAI
from dotenv import load_dotenv
import os
import re

def evaluate_response(response, reference, question):
    """
    Simulated LLM-as-judge scoring (0–10)
    Replace with real judge model if needed
    """
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    client = OpenAI(api_key=api_key)

    judge_prompt = f"""
    You are an expert evaluator. I will give you a Question, the Ground-Truth Answer, and an LLM's Response.
    Please evaluate the LLM Response based on Accuracy, Clarity, and Completeness.

    Question: {question}
    Answer: {response}
    Ground Truth: {reference}

    First, write a brief explanation of what the LLM got right and wrong. 
    Then, on a new line, write "SCORE: X" where X is a number from 1 to 10.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": judge_prompt}]
    )

    try:
        content = response.choices[0].message.content.strip()
        match = re.search(r"SCORE:\s*(\d+(\.\d+)?)", content, re.IGNORECASE)
        if match:
            return float(match.group(1))
        return 0.0
    except Exception as e:
        print(f"Evaluation missing or failed: {e}")
        return 0.0

    #return round(random.uniform(6, 10), 2)

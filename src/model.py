import time
import random
import os
from dotenv import load_dotenv
from groq import Groq
from openai import OpenAI

def call_gpt_model(model_name, prompt):
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    client = OpenAI(api_key=api_key)
    start = time.time()
    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    end = time.time()

    text = response.choices[0].message.content
    usage = response.usage

    return text, end-start, response.usage.total_tokens


def call_groq_model(model_name, prompt):
    load_dotenv()
    api_key = os.getenv("GROQ_API_KEY")
    client = Groq(api_key=api_key)
    start = time.time()
    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    end = time.time()

    text = response.choices[0].message.content
    usage = response.usage

    return text, end-start, response.usage.total_tokens


def run_model(model, prompt):
    if model["name"].lower().startswith("gpt"):
        return call_gpt_model(model["name"], prompt)
    else:
        return call_groq_model(model["name"], prompt)

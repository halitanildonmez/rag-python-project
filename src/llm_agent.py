import logging
from ollama import chat
import requests
import json

def start_ollama_if_not_running():
    try:
        requests.get("http://localhost:11434")
    except requests.ConnectionError:
        print("Ollama is already running")

class LlmAgent:
    def __init__(self):
        pass

    def prompt_agent(self, prompt: str, max_retries: int = 3) -> dict:
        for _ in range(max_retries):
            try:
                response = chat(model='llama3.1:8b', messages=[
                    {
                        'role': 'user',
                        'content': f'{prompt}',
                    },
                ], format='json')

                print(response)
                parsed = json.loads(response.message.content)

                return {
                    "response": parsed,
                }
            except Exception as e:
                print(e)
        return {
            "analysis": ""
        }
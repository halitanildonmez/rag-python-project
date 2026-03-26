import logging
from ollama import chat
import requests
import json
import config
import logging

from prompt_generator import generate_prompt

logger = logging.getLogger(__name__)

def start_ollama_if_not_running():
    try:
        requests.get("http://localhost:11434")
    except requests.ConnectionError:
        print("Ollama is already running")

class LlmAgent:
    def prompt_agent(self, question: str, context: str,  max_retries: int = config.NUM_RETRIES) -> dict:
        for _ in range(max_retries):
            error_message = ""
            try:
                prompt = generate_prompt(question, context, error_message)
                response = chat(model='llama3.1:8b', messages=[
                    {
                        'role': 'user',
                        'content': f'{prompt}',
                    },
                ], format='json')
                logger.info("raw response {}", response)
                parsed = json.loads(response.message.content)
                return {
                    "response": parsed,
                }
            except Exception as e:
                error_message += f"\n{e}"
        return {
            "analysis": ""
        }
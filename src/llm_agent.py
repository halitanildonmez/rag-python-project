from ollama import chat
import requests
import config
import logging
from prompt_generator import generate_prompt
from exceptions import LLMError
from llm_response import LLMResponse

logger = logging.getLogger(__name__)

def start_ollama_if_not_running():
    try:
        requests.get(config.OLLAMA_MODEL_URL)
    except requests.ConnectionError:
        raise LLMError("failed to connect to the server")

def prompt_agent(question: str, context: str,  max_retries: int = config.NUM_RETRIES) -> LLMResponse:
    error_message = ""
    for _ in range(max_retries):
        try:
            prompt = generate_prompt(question, context, error_message)
            response = chat(model=config.OLLAMA_MODEL, messages=[
                {
                    'role': 'user',
                    'content': f'{prompt}',
                },
            ], format=LLMResponse.model_json_schema())
            logger.debug(f"{error_message}: {response}")
            parsed = LLMResponse.model_validate_json(response.message.content)
            logger.debug(f"Parsed response: {parsed}")
            return parsed
        except Exception as e:
            error_message = f"{e}"
    raise LLMError("failed to run the agent")
import os
import logging
from dotenv import load_dotenv
from ollama import Client

load_dotenv()

logger = logging.getLogger(__name__)


class CloudOllamaLLM:
    """
    Ollama Cloud LLM client for remote inference.
    Supports streaming and multi-model usage.
    """

    def __init__(
        self,
        model="minimax-m2:cloud",
        temperature=0.2,
    ):
        self.model = model
        self.temperature = temperature

        api_key = os.getenv("OLLAMA_API_KEY")

        if not api_key:
            raise ValueError("OLLAMA_API_KEY not found in .env")

        self.client = Client(
            host="https://ollama.com",
            headers={"Authorization": f"Bearer {api_key}"}
        )

        logger.info(f"Ollama Cloud model initialized: {model}")

    def generate(self, prompt: str, stream=False):

        messages = [
            {"role": "user", "content": prompt}
        ]

        try:
            if stream:
                result = ""
                for part in self.client.chat(
                    self.model,
                    messages=messages,
                    stream=True
                ):
                    content = part["message"]["content"]
                    print(content, end="", flush=True)
                    result += content
                return result

            response = self.client.chat(
                self.model,
                messages=messages
            )

            return response["message"]["content"]

        except Exception as e:
            logger.error(f"Ollama Cloud Error: {e}")
            return f"Error: {str(e)}"

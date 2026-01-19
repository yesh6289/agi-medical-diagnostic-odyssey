from langchain_ollama import OllamaLLM

class BaseAgent:
    def __init__(self, model_name: str, system_prompt: str):
        self.llm = OllamaLLM(model=model_name)
        self.system_prompt = system_prompt

    def run(self, input_text: str) -> str:
        prompt = f"""
            {self.system_prompt}

            INPUT:
            {input_text}

            Respond concisely and do NOT give a final diagnosis.
        """
        return self.llm.invoke(prompt)

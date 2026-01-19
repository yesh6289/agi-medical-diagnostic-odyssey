from langchain_community.llms import Ollama

class BaseAgent:
    def __init__(self, role_prompt):
        self.llm = Ollama(model="llama3:8b")
        self.role_prompt = role_prompt

    def run(self, input_text):
        prompt = f"{self.role_prompt}\n\n{input_text}"
        return self.llm.invoke(prompt)

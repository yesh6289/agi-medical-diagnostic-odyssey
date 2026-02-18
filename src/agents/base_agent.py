from src.utils.cloud_ollama_llm import CloudOllamaLLM
from src.rag.retrieve_context import retrieve_context

class BaseAgent:
    def __init__(self, model_name, system_prompt):
        self.llm = CloudOllamaLLM(model=model_name)
        self.system_prompt = system_prompt

    def run(self, input_text):
        # Retrieve clinical evidence
        rag_context = retrieve_context(input_text)
        
        prompt = f"""
        {self.system_prompt}

        INPUT DATA:
        {input_text}
        
        RETRIEVED CLINICAL CONTEXT:
        {rag_context}

        INSTRUCTIONS:
        - Focus strictly on your specialist role.
        - Use retrieved clinical evidence in your reasoning when available.
        - If no external evidence is found, rely on precise medical reasoning.
        - Do NOT provide a final diagnosis; provide analysis only.
        - Clearly state uncertainty if data is incomplete or ambiguous.
        - Keep the response concise, structured, and clinically relevant.

        RESPONSE:
        """


        return self.llm.generate(prompt)

from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="llama3:8b")

def synthesize(reasoning_state):
    prompt = f"""
        You are an attending physician.
        Based on the multi-agent analysis below,
        produce a ranked list of possible diagnoses with reasoning.

        {reasoning_state}
    """
    return llm.invoke(prompt)

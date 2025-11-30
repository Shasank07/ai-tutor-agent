from agents.llm_wrapper import LLMWrapper

llm = LLMWrapper(backend="ollama")

out = llm.generate_text("Write JSON: {\"hello\": \"world\"}")
print(out)

import subprocess
import json

class LLM:
    def __init__(self, model="qwen2.5:1.5b"):
        self.model = model

    def ask(self, prompt: str) -> str:
        cmd = ["ollama", "run", self.model]
        try:
            out = subprocess.check_output(cmd, input=prompt.encode(), stderr=subprocess.STDOUT)
            return out.decode().strip()
        except Exception as e:
            return f"ERROR: {e}"

import re
import json

def repair_json(text: str):
    # extract first [] or {}
    match = re.search(r'(\{.*\}|\[.*\])', text, re.DOTALL)
    if match:
        chunk = match.group(1)
        try:
            return json.loads(chunk)
        except:
            pass
    return None

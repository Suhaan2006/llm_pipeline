import json

def safe_parse(output):
    try:
        return json.loads(output)
    except json.JSONDecodeError:
        # attempt fix
        try:
            cleaned = output.strip().split("```")[-1]
            return json.loads(cleaned)
        except:
            return {"error": "Invalid JSON", "raw": output}
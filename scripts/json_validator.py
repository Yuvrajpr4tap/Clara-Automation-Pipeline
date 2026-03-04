import json

def parse_json(raw):

    start = raw.find("{")
    end = raw.rfind("}") + 1

    clean = raw[start:end]

    return json.loads(clean)
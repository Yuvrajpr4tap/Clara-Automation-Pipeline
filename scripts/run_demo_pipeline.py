import os
import json
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from extract_account import extract_account
from json_validator import parse_json
from generate_agent_prompt import generate_prompt
from generate_agent_spec import generate_agent_spec
from transcribe_audio import transcribe_audio


INPUT_FOLDER = "inputs/demo_calls"
OUTPUT_FOLDER = "outputs/accounts"
TRANSCRIPT_FOLDER = "transcripts"


def process_demo(account_id, transcript):

    extraction_prompt = open(
        "prompts/extraction_prompt.txt"
    ).read()

    raw = extract_account(transcript, extraction_prompt)

    memo = parse_json(raw)

    template = open(
        "prompts/agent_prompt_template.txt"
    ).read()

    agent_prompt = generate_prompt(memo, template)

    spec = generate_agent_spec(
        account_id,
        agent_prompt,
        memo,
        "v1"
    )

    base = f"{OUTPUT_FOLDER}/{account_id}/v1"

    # Idempotent check
    if os.path.exists(base):
        print(f"⏩ {account_id} already processed")
        return

    os.makedirs(base, exist_ok=True)

    json.dump(
        memo,
        open(f"{base}/memo.json", "w"),
        indent=2
    )

    json.dump(
        spec,
        open(f"{base}/agent_spec.json", "w"),
        indent=2
    )

    print(f"✅ Generated v1 agent for {account_id}")


if __name__ == "__main__":

    os.makedirs(TRANSCRIPT_FOLDER, exist_ok=True)

    files = os.listdir(INPUT_FOLDER)

    for file in files:

        path = os.path.join(INPUT_FOLDER, file)

        account_id = file.split(".")[0]

        # Audio transcription
        if file.endswith((".wav", ".mp3", ".m4a")):

            print(f"🎧 Transcribing {file}")

            transcript = transcribe_audio(path)

            with open(
                f"{TRANSCRIPT_FOLDER}/{account_id}.txt",
                "w"
            ) as f:
                f.write(transcript)

        else:

            transcript = open(path).read()

        process_demo(account_id, transcript)
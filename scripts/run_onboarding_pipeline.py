import os
import json
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from extract_account import extract_account
from json_validator import parse_json
from merge_updates import merge_dict
from generate_agent_prompt import generate_prompt
from generate_agent_spec import generate_agent_spec
from generate_changelog import generate_changelog
from transcribe_audio import transcribe_audio


INPUT_FOLDER = "inputs/onboarding_calls"
OUTPUT_FOLDER = "outputs/accounts"
TRANSCRIPT_FOLDER = "transcripts"


def process_onboarding(account_id, transcript):

    extraction_prompt = open(
        "prompts/extraction_prompt.txt"
    ).read()

    raw = extract_account(transcript, extraction_prompt)

    update = parse_json(raw)

    v1_path = f"{OUTPUT_FOLDER}/{account_id}/v1/memo.json"

    if not os.path.exists(v1_path):
        print(f"⚠️ v1 memo missing for {account_id}")
        return

    v1 = json.load(open(v1_path))

    v2 = merge_dict(v1, update)

    template = open(
        "prompts/agent_prompt_template.txt"
    ).read()

    agent_prompt = generate_prompt(v2, template)

    spec = generate_agent_spec(
        account_id,
        agent_prompt,
        v2,
        "v2"
    )

    base = f"{OUTPUT_FOLDER}/{account_id}/v2"

    os.makedirs(base, exist_ok=True)

    json.dump(
        v2,
        open(f"{base}/memo.json", "w"),
        indent=2
    )

    json.dump(
        spec,
        open(f"{base}/agent_spec.json", "w"),
        indent=2
    )

    changes = generate_changelog(v1, v2)

    open(
        f"{OUTPUT_FOLDER}/{account_id}/changes.md",
        "w"
    ).write(changes)

    print(f"✅ Updated {account_id} to v2")


if __name__ == "__main__":

    os.makedirs(TRANSCRIPT_FOLDER, exist_ok=True)

    files = os.listdir(INPUT_FOLDER)

    for file in files:

        path = os.path.join(INPUT_FOLDER, file)

        account_id = file.split(".")[0]

        if file.endswith((".wav", ".mp3", ".m4a")):

            print(f"🎧 Transcribing {file}")

            transcript = transcribe_audio(path)

            with open(
                f"{TRANSCRIPT_FOLDER}/{account_id}_onboarding.txt",
                "w"
            ) as f:
                f.write(transcript)

        else:

            transcript = open(path).read()

        process_onboarding(account_id, transcript)
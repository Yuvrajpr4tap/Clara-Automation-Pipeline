from utils.ollama_client import generate

def extract_account(transcript, prompt_template):

    prompt = prompt_template.replace(
        "{{TRANSCRIPT}}",
        transcript
    )

    response = generate(prompt)

    return response
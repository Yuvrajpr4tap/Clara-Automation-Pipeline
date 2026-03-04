def generate_prompt(memo, template):

    prompt = template

    prompt = prompt.replace(
        "{{company_name}}",
        memo.get("company_name","Service Company")
    )

    return prompt
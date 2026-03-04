def generate_agent_spec(account_id, prompt, memo, version):

    return {

        "agent_name": f"{memo.get('company_name','Service')} Agent",

        "version": version,

        "voice_style": "professional",

        "variables": {

            "business_hours": memo.get("business_hours"),

            "office_address": memo.get("office_address")

        },

        "system_prompt": prompt,

        "transfer_protocol": memo.get(
            "call_transfer_rules",
            {"timeout":60}
        )
    }
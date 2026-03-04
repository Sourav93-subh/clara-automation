import os
import sys
import json

OUTPUT_FOLDER = "../outputs/accounts"

def build_agent_spec(memo, version):
    return {
        "agent_name": memo["account_id"],
        "version": version,
        "voice_style": "professional, calm, clear",

        "key_variables": {
            "business_hours": memo["business_hours"],
            "emergency_triggers": memo["emergency_definition"],
            "timezone": memo["business_hours"].get("timezone", ""),
            "office_address": memo.get("office_address", "")
        },

        "system_prompt": f"""
You are a professional answering agent for {memo['company_name']}.

Business Hours:
Days: {memo['business_hours']['days']}
Time: {memo['business_hours']['start']} to {memo['business_hours']['end']}
Timezone: {memo['business_hours'].get('timezone', '')}

Services Offered:
{', '.join(memo.get('services_supported', []))}

Emergency Definition:
{memo['emergency_definition']}

Instructions:
1. Greet the caller professionally.
2. Determine if the issue is an emergency.
3. If emergency:
   - Collect caller name
   - Collect phone number
   - Collect address
   - Attempt immediate transfer.
4. If non-emergency:
   - Collect necessary details
   - Schedule callback during business hours.
5. If transfer fails:
   - Reassure caller
   - Confirm callback.

Always remain calm, clear, and professional.
""",

        "call_transfer_protocol": {
            "attempt_immediate_transfer": True,
            "timeout_seconds": memo["call_transfer_rules"].get("timeout_seconds", ""),
            "retry_count": memo["call_transfer_rules"].get("retry_count", ""),
            "on_failure_message": memo["call_transfer_rules"].get("failure_message", "")
        },

        "fallback_protocol": {
            "collect_callback_info": True,
            "confirm_next_steps": True
        },

        "tool_placeholders": [
            "create_job",
            "transfer_call",
            "log_call"
        ]
    }


def main():
    if len(sys.argv) < 3:
        print("Usage: python3 generate_agent.py <filename.txt> <version>")
        return

    filename = sys.argv[1]
    version = sys.argv[2]

    account_id = os.path.splitext(filename)[0]

    memo_path = os.path.join(
        OUTPUT_FOLDER,
        account_id,
        version,
        "memo.json"
    )

    if not os.path.exists(memo_path):
        print("Memo file not found.")
        return

    with open(memo_path, "r", encoding="utf-8") as f:
        memo = json.load(f)

    agent_spec = build_agent_spec(memo, version)

    agent_path = os.path.join(
        OUTPUT_FOLDER,
        account_id,
        version,
        "agent_spec.json"
    )

    with open(agent_path, "w", encoding="utf-8") as f:
        json.dump(agent_spec, f, indent=4)

    print(f"Created agent_spec.json for {account_id} ({version})")


if __name__ == "__main__":
    main()


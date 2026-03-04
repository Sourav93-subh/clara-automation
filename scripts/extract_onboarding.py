import os
import json


def extract_onboarding_updates(text):
    updates = {}

    text_lower = text.lower()

    # Services detection
    services = []
    if "residential" in text_lower:
        services.append("residential")
    if "commercial" in text_lower:
        services.append("commercial")
    if "service calls" in text_lower:
        services.append("service_calls")
    if "projects" in text_lower:
        services.append("projects")

    if services:
        updates["services_supported"] = services

    # CRM integration detection
    if "jobber" in text_lower:
        updates["integration_constraints"] = ["Jobber CRM integration in progress"]

    # Trial info
    if "$249" in text or "249/month" in text_lower:
        updates["trial_plan"] = "3-month trial at $249/month for 500 call minutes"

    # Call automation requirement
    if "24/7" in text or "virtual receptionist" in text_lower:
        updates["call_automation"] = "24/7 AI virtual receptionist required"

    return updates


def generate_v2(account_id):
    v1_path = f"../outputs/accounts/{account_id}/v1/memo.json"
    onboarding_path = f"../dataset/onboarding/{account_id}.txt"

    if not os.path.exists(v1_path):
        print("v1 memo not found.")
        return

    if not os.path.exists(onboarding_path):
        print("Onboarding file not found.")
        return

    with open(v1_path, "r") as f:
        memo_v1 = json.load(f)

    with open(onboarding_path, "r") as f:
        onboarding_text = f.read()

    updates = extract_onboarding_updates(onboarding_text)

    memo_v2 = memo_v1.copy()

    # Apply updates
    for key, value in updates.items():
        memo_v2[key] = value

    # Create v2 folder
    v2_dir = f"../outputs/accounts/{account_id}/v2"
    os.makedirs(v2_dir, exist_ok=True)

    # Save updated memo
    with open(os.path.join(v2_dir, "memo.json"), "w") as f:
        json.dump(memo_v2, f, indent=2)

    # Save changelog
    with open(os.path.join(v2_dir, "changelog.json"), "w") as f:
        json.dump(updates, f, indent=2)

    print(f"Created v2 memo and changelog for {account_id}")


if __name__ == "__main__":
    generate_v2("bens_electric")
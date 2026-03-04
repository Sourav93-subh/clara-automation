import os
import re
import json
import copy
from schema import ACCOUNT_MEMO_TEMPLATE

# -------- CONFIG --------
DEMO_FOLDER = "../dataset/demo"
OUTPUT_FOLDER = "../outputs/accounts"

EMERGENCY_KEYWORDS = [
    "fire",
    "sprinkler",
    "burst pipe",
    "gas leak",
    "alarm triggered",
    "flood",
    "water leak",
    "no heat",
    "smoke"
]

DAYS_PATTERN = r"(monday|tuesday|wednesday|thursday|friday|saturday|sunday|mon|tue|wed|thu|fri|sat|sun)"
TIME_PATTERN = r"(\d{1,2}(:\d{2})?\s?(am|pm))"

# ------------------------

def extract_company_name(text):
    match = re.search(r"([A-Z][a-zA-Z0-9&\s]+?(Electric|Plumbing|HVAC|Fire|Services|Solutions))", text)
    if match:
        return match.group(1).strip()
    return ""


def extract_business_hours(text, memo):
    days = re.findall(DAYS_PATTERN, text.lower())
    times = re.findall(TIME_PATTERN, text.lower())

    if days:
        memo["business_hours"]["days"] = list(set(days))

    if len(times) >= 2:
        memo["business_hours"]["start"] = times[0][0]
        memo["business_hours"]["end"] = times[1][0]

    if not memo["business_hours"]["days"] or not memo["business_hours"]["start"]:
        memo["questions_or_unknowns"].append(
            "Business hours not clearly specified in demo call."
        )


def extract_emergencies(text, memo):
    found = []
    for keyword in EMERGENCY_KEYWORDS:
        if keyword in text.lower():
            found.append(keyword)

    memo["emergency_definition"] = list(set(found))

    if not found:
        memo["questions_or_unknowns"].append(
            "Emergency definitions not clearly specified in demo call."
        )


def extract_timeout(text, memo):
    timeout_match = re.search(r"(\d+)\s?(seconds|second|sec)", text.lower())
    if timeout_match:
        memo["call_transfer_rules"]["timeout_seconds"] = timeout_match.group(1)
    else:
        memo["questions_or_unknowns"].append(
            "Transfer timeout not specified in demo call."
        )


def extract_integration_constraints(text, memo):
    if "never create" in text.lower():
        lines = text.split(".")
        for line in lines:
            if "never create" in line.lower():
                memo["integration_constraints"].append(line.strip())


def build_flow_summaries(memo):
    memo["office_hours_flow_summary"] = (
        "Greet caller, ask purpose, collect name and number, route or transfer call. "
        "If transfer fails, reassure caller and confirm follow-up."
    )

    memo["after_hours_flow_summary"] = (
        "Greet caller, confirm emergency status. "
        "If emergency, collect name, number, and address immediately and attempt transfer. "
        "If transfer fails, assure quick callback."
    )


def process_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    memo = copy.deepcopy(ACCOUNT_MEMO_TEMPLATE)

    # ✅ Deterministic account_id from filename
    filename = os.path.basename(filepath)
    account_id = os.path.splitext(filename)[0]

    memo["account_id"] = account_id

    # Extract company name (fallback to filename if not found)
    company_name = extract_company_name(text)
    if not company_name:
        memo["questions_or_unknowns"].append(
            "Company name not clearly identified in demo call."
        )
        company_name = account_id.replace("_", " ").title()

    memo["company_name"] = company_name

    extract_business_hours(text, memo)
    extract_emergencies(text, memo)
    extract_timeout(text, memo)
    extract_integration_constraints(text, memo)
    build_flow_summaries(memo)

    save_output(account_id, memo)


def save_output(account_id, memo):
    account_path = os.path.join(OUTPUT_FOLDER, account_id, "v1")
    os.makedirs(account_path, exist_ok=True)

    memo_path = os.path.join(account_path, "memo.json")

    if os.path.exists(memo_path):
        print(f"v1 already exists for {account_id}. Skipping.")
        return

    with open(memo_path, "w", encoding="utf-8") as f:
        json.dump(memo, f, indent=4)

    print(f"Created v1 memo for {account_id}")


def run_batch():
    if not os.path.exists(DEMO_FOLDER):
        print("Demo folder not found.")
        return

    for filename in os.listdir(DEMO_FOLDER):
        if filename.endswith(".txt"):
            filepath = os.path.join(DEMO_FOLDER, filename)
            print(f"\nProcessing demo file: {filename}")
            process_file(filepath)


if __name__ == "__main__":
    run_batch()

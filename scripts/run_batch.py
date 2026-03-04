import os
import subprocess

DEMO_DIR = "../dataset/demo"
ONBOARDING_DIR = "../dataset/onboarding"

print("\n=== Starting Batch Processing ===\n")

# -------------------------
# PROCESS DEMO FILES (v1)
# -------------------------
if os.path.exists(DEMO_DIR):
    demo_files = [f for f in os.listdir(DEMO_DIR) if f.endswith(".txt")]

    for file in demo_files:
        print(f"\nProcessing demo file: {file}")

        # Run demo extraction
        subprocess.run(["python3", "extract_demo.py", file])

        # Generate agent spec for v1
        subprocess.run(["python3", "generate_agent.py", file, "v1"])

        print(f"Completed v1 for: {file}")

else:
    print("Demo directory not found.")


# -------------------------
# PROCESS ONBOARDING FILES (v2)
# -------------------------
if os.path.exists(ONBOARDING_DIR):
    onboarding_files = [f for f in os.listdir(ONBOARDING_DIR) if f.endswith(".txt")]

    for file in onboarding_files:
        print(f"\nProcessing onboarding file: {file}")

        # Run onboarding extraction
        subprocess.run(["python3", "extract_onboarding.py", file])

        # Generate agent spec for v2
        subprocess.run(["python3", "generate_agent.py", file, "v2"])

        print(f"Completed v2 for: {file}")

else:
    print("Onboarding directory not found.")


print("\n=== Batch Processing Complete ===\n")
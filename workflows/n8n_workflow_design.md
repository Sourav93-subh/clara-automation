# n8n Workflow Design (Zero-Cost Automation)

## Overview

This document describes the intended orchestration workflow for the Clara Answers automation pipeline.

Although the core extraction and agent generation logic is implemented in Python scripts, this document outlines how the workflow would be orchestrated in n8n (self-hosted free tier).

---

## Pipeline A: Demo → Preliminary Agent (v1)

Trigger:
- Manual trigger OR file drop into /dataset/demo

Steps:
1. Read transcript file from dataset/demo
2. Execute `extract_demo.py`
3. Execute `generate_agent.py <filename> v1`
4. Store generated:
   - memo.json
   - agent_spec.json
5. Create task tracker item (mocked integration)
6. Log success

Output:
- outputs/accounts/<account_id>/v1/

---

## Pipeline B: Onboarding → Agent Update (v2)

Trigger:
- File drop into /dataset/onboarding

Steps:
1. Read onboarding summary file
2. Execute `extract_onboarding.py`
3. Execute `generate_agent.py <filename> v2`
4. Generate changelog
5. Store updated:
   - memo.json (v2)
   - agent_spec.json (v2)
   - changelog.json
6. Log success

Output:
- outputs/accounts/<account_id>/v2/

---

## Idempotency

- v1 memo is not overwritten if already exists.
- v2 updates regenerate cleanly.
- Running batch multiple times does not corrupt outputs.

---

## Production Version (Future Improvements)

- Deploy n8n via Docker.
- Replace manual triggers with webhook ingestion.
- Integrate real Retell API for programmatic agent creation.
- Store structured data in Supabase.
- Add monitoring and error alerts.
# Clara AI Assignment

## Overview

This project implements a zero-cost, reproducible automation pipeline that:

- Processes demo call transcripts and generates a structured Account Memo (v1).

- Produces a corresponding Retell Agent Draft Specification (v1).

- Processes onboarding transcripts or summaries.

- Applies updates to generate Account Memo v2, a Retell Agent Draft v2, and a structured changelog.

- Supports batch execution across multiple accounts.

The system is deterministic, version-controlled, and designed for scalability.

No paid APIs, subscriptions, or external services are used.


## Architecture Summary

Pipeline A:
Demo Transcript → Structured Memo (v1) → Agent Spec (v1)

Pipeline B:
Onboarding Input → Memo Update (v2) → Agent Spec (v2) → Changelog

Batch execution is supported via a single runner script.

## Project Structure

clara-automation/
│
├── dataset/
│   ├── demo/                 # Demo call transcripts
│   └── onboarding/           # Onboarding transcripts or summaries
│
├── scripts/
│   ├── extract_demo.py
│   ├── extract_onboarding.py
│   ├── generate_agent.py
│   ├── run_batch.py          # Batch processor (all accounts)
│   └── schema.py
│
├── outputs/
│   └── accounts/
│       └── <account_id>/
│           ├── v1/
│           │   ├── memo.json
│           │   └── agent_spec.json
│           └── v2/
│               ├── memo.json
│               ├── agent_spec.json
│               └── changelog.json
│
├── workflows/
│   └── n8n_workflow_design.md
│
└── README.md


## How To Run

### From project root:

cd scripts
python3 run_batch.py

**This will:**

- Process all .txt files in dataset/demo/

- Generate v1 memo and agent spec

- Process all .txt files in dataset/onboarding/

- Generate v2 memo, changelog, and updated agent spec

- Print structured logs

The system supports multiple accounts automatically.


**Output Format:**

**For each account:**

**v1**

- memo.json

- agent_spec.json

**v2**

- memo.json (updated)

- agent_spec.json (updated)

- changelog.json

All outputs are stored in:

outputs/accounts/<account_id>/


## Each memo contains:

- account_id

- company_name

- business_hours

- office_address

- services_supported

- emergency_definition

- emergency_routing_rules

- non_emergency_routing_rules

- call_transfer_rules

- integration_constraints

- after_hours_flow_summary

- office_hours_flow_summary

- questions_or_unknowns

- notes

Unknown or missing data is explicitly flagged.

No hallucinated values are inserted.

## Retell Agent Draft Specification

**Each agent specification includes:**

- agent_name

- version (v1 or v2)

- voice_style

- key_variables

- structured system_prompt

- call_transfer_protocol

- fallback_protocol

- tool_placeholders (mocked)

This mirrors how a production Retell configuration would be structured.

## Idempotency & Reliability

- v1 memo is not overwritten if it already exists.

- v2 updates regenerate safely.

- Running batch multiple times does not corrupt outputs.

- account_id is deterministically derived from filename.

## This ensures repeatable execution.

- Zero-Cost Compliance

- No paid APIs used.

- No external LLM APIs called.

- All extraction is rule-based and local.

- Fully reproducible locally.

## Orchestration Design

**See:**

/workflows/n8n_workflow_design.md

This document outlines how the same pipeline would be orchestrated using self-hosted n8n in production.

The current implementation uses Python scripts as the execution engine.

## Design Decisions

- Deterministic account_id derived from filename.

- Strict separation between demo extraction (v1) and onboarding updates (v2).

- Explicit unknown tracking instead of guessing.

- Versioned output folders to preserve audit history.

- Clean modular architecture with separation of concerns.

## Known Limitations

- Extraction is rule-based and may miss nuanced language.

- No real Retell API integration (mocked agent spec output).

- No persistent database (local JSON storage only).

- No automated webhook triggers (batch runner instead).

## Production Improvements 

- Self-hosted n8n Docker orchestration.

- Real Retell API integration.

- Supabase or PostgreSQL for structured storage.

- Structured diff viewer UI.

- Monitoring and retry logic.

- Automated webhook ingestion.

## What This Demonstrates

- Structured systems thinking and workflow design

- Version-controlled automation architecture (v1 → v2 lifecycle)

- Deterministic data extraction with explicit unknown handling

- Batch processing across multiple accounts

- Clean, modular, and reproducible engineering design

- Strict adherence to zero-cost constraints
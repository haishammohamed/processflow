# ProcessFlow  Service Request Approval (Business Rules)

A small Python mini project that simulates a real business process: service request approval.

## What it does
- User enters a request type and amount
- Applies business rules to decide:
  - APPROVED
  - MANAGER_REVIEW
  - REJECTED
- Stores multiple requests in memory (history)
- Exports history to `requests.csv` (business-friendly output)

## Rules (v3)
- amount <= 200 → APPROVED
- 200 < amount <= 1000 → MANAGER_REVIEW
- amount > 1000 → REJECTED
- unknown request type / negative amount → REJECTED

## Run
```bash
python processflow.py

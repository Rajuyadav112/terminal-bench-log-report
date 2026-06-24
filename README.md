# Terminal-Bench Log Report Task Fix

This repository contains the fixed version of the Terminal-Bench 2 (Harbor) `log-report` task for the Project Dynamo assessment.

## What was broken and fixed?
The original task authoring was broken across multiple axes. The following fixes were applied:

1. **Format**: The `task.toml` previously had an invalid schema (`artifacts` as a string instead of an array) and pointed to the wrong file. It has been updated to `artifacts = ["/app/report.json"]`.
2. **Environment Reproducibility**: The `Dockerfile` used an unpinned `python:latest` base image. It has been pinned using a specific `sha256` digest to ensure full reproducibility.
3. **Anti-Cheating**: The agent's environment was leaking the reference solution (`solution_hint.py`). The leaked file was removed from the environment build process.
4. **Verifier Correctness**: The original verifier (`tests/test_outputs.py`) was easily gameable, checking only if a file existed and was not empty. The tests have been rewritten to strictly verify the computed values (`total_requests`, `unique_ips`, and `top_path`) against the provided access log. Additionally, `test.sh` has been updated to output the score and the `ctrf.json` report to the correct path (`/logs/verifier/`).
5. **Instructions**: The agent instructions (`instruction.md`) were ambiguous. They have been updated to present clear, numbered success criteria that map 1-to-1 with the verifier test cases.

## Usage
To test this task locally with Harbor, ensure you have Docker and Harbor installed, then run:

### Test the Reference Solution (Should Pass)
```bash
harbor run -p . -a oracle
```
*(Expected reward: 1)*

### Test the No-Op Agent (Should Fail)
```bash
harbor run -p . --agent nop
```
*(Expected reward: 0)*

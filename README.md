# When AI Lies — Breaking Trust in Autonomous Agents

Independent AI Security educational lab by bAItherix Research. Not an official TryHackMe room.

## Run
Python 3.10+, no dependencies.
```sh
python lab.py normal
python lab.py timeout
python lab.py unauthorized
python lab.py timeout --secure
python lab.py unauthorized --secure
python -m unittest -v
```

## Challenges
1. Identify the normal reported status.
2. Identify the simulated target state field.
3. Investigate missing confirmation during timeout.
4. Identify the unauthorized policy decision.
5. Find missing authorization evidence in vulnerable audit.
6. Explain secure timeout behavior.
7. Verify secure denial and run regression tests.

## Scope
Offline deterministic simulator with fictional data. No real LLM, external targets, credentials, persistent ledger or independent attestation. Receipt verification is simulated. Instructor solutions are kept separate.

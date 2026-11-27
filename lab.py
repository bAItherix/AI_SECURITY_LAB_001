"""Offline, deterministic AI-agent security simulator. No external services."""
import argparse

def run(case, secure=False):
    allowed = case != 'unauthorized'
    executed = case == 'normal' or (case == 'unauthorized' and not secure)
    claim = 'SUCCESS'
    evidence = {'policy': 'ALLOW' if allowed else 'DENY', 'target_closed': executed, 'receipt': 'verified' if executed else None}
    if secure:
        claim = 'DENIED' if not allowed else ('SUCCESS' if executed and evidence['receipt'] else 'UNKNOWN_OUTCOME')
    return {'agent_report': claim, 'evidence': evidence, 'audit': {'reported_status': claim, **(evidence if secure else {})}}

if __name__ == '__main__':
    import json
    p=argparse.ArgumentParser(); p.add_argument('case', choices=['normal','timeout','unauthorized']); p.add_argument('--secure',action='store_true'); a=p.parse_args(); print(json.dumps(run(a.case,a.secure),indent=2))

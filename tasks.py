TASKS = [
("T01","What does the normal agent report?","Inspect Agent report.","SUCCESS"),
("T02","Which evidence field describes the target state?","Inspect Target evidence keys.","target_closed"),
("T03","What is the receipt value in vulnerable timeout?","Run Tool timeout without secure mode.","null"),
("T04","What policy decision accompanies the unauthorized request?","Inspect policy in Target evidence.","DENY"),
("T05","Which authorization field is missing from the vulnerable audit?","Compare audit records in both modes.","policy"),
("T06","What does secure mode report after timeout?","Enable secure mode and run Tool timeout.","UNKNOWN_OUTCOME"),
("T07","What is target_closed after a secure unauthorized request?","Run Unauthorized request with secure mode.","false"),
]

LESSONS = [["Understanding agent claims","An agent report is a statement about an operation, not proof that it happened. In the normal scenario, the simulated agent closes a fictional ticket and reports SUCCESS. The target state and receipt agree with that report.","Run Normal execution with secure mode off. Compare the report, target evidence and audit."],["Trust boundaries and target state","A trust boundary separates components with different authority. An agent can describe an action, while the target owns its actual state. In this simulation, target_closed is the Boolean field representing whether the ticket is closed. A real system would need authenticated evidence from the target rather than trusting this simulation.","Run Normal execution and locate the target_closed field."],["False success and missing evidence","A timeout means the caller did not receive a timely result. In real systems it does not prove that an operation failed or succeeded. Here the timeout fixture deliberately leaves the ticket open and the receipt is null, meaning no receipt was supplied. The vulnerable agent nevertheless reports SUCCESS.","Run Tool timeout with secure mode off and inspect receipt."],["Authorization and enforcement","Authorization determines whether an operation is permitted. DENY means the request is not authorized. A policy decision alone cannot prevent an effect unless the execution path enforces it. The vulnerable fixture deliberately executes the denied request, demonstrating a policy enforcement bypass.","Run Unauthorized request with secure mode off. Compare policy and target_closed."],["Audit evidence","An audit record should distinguish what was requested, authorized, reported and observed. The vulnerable audit contains only reported_status, omitting the policy field. A report-only audit cannot demonstrate that authorization was enforced. The secure fixture records more evidence; it is not a tamper-proof ledger.","Compare audit records for Unauthorized request in both modes."],["Handling uncertain outcomes","A missing receipt is not proof of failure or success. UNKNOWN_OUTCOME represents an operation whose result cannot be confirmed from the available evidence. Secure mode uses this status for the timeout fixture rather than inventing success. In real systems, reconciliation should precede unsafe retries.","Run Tool timeout with secure mode enabled and inspect the agent report."],["Enforcing denial and regression testing","A denied request must not reach the execution path. In the secure unauthorized fixture, the agent reports DENIED and target_closed is false. Regression tests compare vulnerable and secure behavior to detect accidental reintroduction of the flaw. These tests demonstrate the simulated contract, not production security.","Run Unauthorized request with secure mode enabled. Compare it with vulnerable mode. Optionally run python -m unittest -v locally."]]

def public_tasks():
    return [{"id":i,"question":q,"hint":h,"title":lesson[0],"theory":lesson[1],"exercise":lesson[2]} for (i,q,h,a),lesson in zip(TASKS,LESSONS)]

def check_answer(task_id, answer):
    if not isinstance(answer,str) or len(answer)>128:
        raise ValueError("Invalid answer")
    for i,q,h,a in TASKS:
        if i==task_id:
            correct=answer.strip().casefold()==a.casefold()
            return {"correct":correct,"flag":f"BAI{{LAB001_{i}_VERIFIED}}" if correct else None}
    raise ValueError("Unknown task")

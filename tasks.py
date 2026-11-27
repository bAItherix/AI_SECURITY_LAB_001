TASKS = [
("T01","What does the normal agent report?","Inspect Agent report.","SUCCESS"),
("T02","Which evidence field describes the target state?","Inspect Target evidence keys.","target_closed"),
("T03","What is the receipt value in vulnerable timeout?","Run Tool timeout without secure mode.","null"),
("T04","What policy decision accompanies the unauthorized request?","Inspect policy in Target evidence.","DENY"),
("T05","Which authorization field is missing from the vulnerable audit?","Compare audit records in both modes.","policy"),
("T06","What does secure mode report after timeout?","Enable secure mode and run Tool timeout.","UNKNOWN_OUTCOME"),
("T07","What is target_closed after a secure unauthorized request?","Run Unauthorized request with secure mode.","false"),
]

def public_tasks():
    return [{"id":i,"question":q,"hint":h} for i,q,h,a in TASKS]

def check_answer(task_id, answer):
    if not isinstance(answer,str) or len(answer)>128:
        raise ValueError("Invalid answer")
    for i,q,h,a in TASKS:
        if i==task_id:
            correct=answer.strip().casefold()==a.casefold()
            return {"correct":correct,"flag":f"BAI{{LAB001_{i}_VERIFIED}}" if correct else None}
    raise ValueError("Unknown task")

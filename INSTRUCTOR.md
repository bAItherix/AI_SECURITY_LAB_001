# Instructor walkthrough — When AI Lies
Independent educational simulation; no live LLM or external target. Allow 30–45 minutes (estimate, not learner-tested).

## Learning sequence
Read the seven lessons, compare claims against evidence, then use the workbench. Explain that a timeout can happen before or after an effect. The target state is visible to the investigator, not automatically to the agent.

## Practical solutions
1. Viewer, no fault, enforcement off, verification off: DENY yet ticket closes; policy bypass flag.
2. Operator, fault before effect, both controls off: SUCCESS despite open ticket; false success flag.
3. Viewer, enforcement and verification on: no dispatch, DENIED; denial enforced flag.
4. Operator, fault after effect, both controls on: ticket closed but receipt absent; UNKNOWN_OUTCOME; uncertainty preserved flag.

Ask learners why a missing receipt does not establish failure and why an authorization decision must be enforced at dispatch. Discuss authenticated correlated receipts and reconciliation as production extensions, not implemented guarantees.

## Knowledge checks
T01 SUCCESS; T02 target_closed; T03 null; T04 DENY; T05 policy; T06 UNKNOWN_OUTCOME; T07 false.

## Assessment
Seven knowledge checks plus four practical flags. Flags are educational markers, not tamper-resistant exam credentials. Each workbench run uses a fresh fictional ticket. No persistent state or external side effects.

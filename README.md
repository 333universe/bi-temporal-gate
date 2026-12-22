# The Bi-Temporal Gate
### `[when₁ → when₂] → if / then / else`

A temporal decision-gate architecture for software systems and autonomous AI agents. Instead of treating decisions as instantaneous static snapshots, `BiTemporalGate` models the **Uncertainty Gap** between when a structural necessity arises (`when₁`) and when environmental pressure forces a reckoning (`when₂`).

## Core Architecture
* **`when₁` (Origin):** Necessity enters the timeline; potential actions open in **superposition**.
* **`else` (Uncertainty Gap):** Time advances; **decoherence** (latency, cost, context drift) erodes optionality while the system gathers signal.
* **`when₂ → if` (Decision Gate / Phase Shift):** Readiness alignment or critical pressure forces an irreversible measurement across the **Event Horizon**.
* **`then / else` (Materialization):** The system collapses into an intentional primary action (`then`) or a controlled fallback (`else`).

## Quickstart
```python
from bi_temporal_gate import AgentActionGate

gate = AgentActionGate(
    intent="Execute production schema migration",
    primary_action=lambda: "Committed zero-downtime migration",
    fallback_action=lambda: "Escalated to human SRE review",
)

print(gate.evaluate_step(current_confidence=0.60, external_load=1.0))  # Superposition open
print(gate.evaluate_step(current_confidence=0.91, external_load=1.0))  # Event Horizon crossed -> then


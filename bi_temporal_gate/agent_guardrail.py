from dataclasses import dataclass
from typing import Any, Callable, Dict


@dataclass
class AgentActionGate:
    """
    AI Agent Tool-Execution Guardrail powered by The Bi-Temporal Gate.
    Holds irreversible actions in superposition across reasoning steps until
    confidence aligns (if -> then) or latency/token friction forces a fallback (when₂ -> else).
    """
    intent: str
    primary_action: Callable[[], str]
    fallback_action: Callable[[], str]
    coherence: float = 1.0          # Tracks remaining reasoning/latency runway
    friction_per_step: float = 0.30 # Cost of each reasoning loop or API hop
    reckoning_floor: float = 0.15   # Critical threshold triggering forced fallback
    confidence_threshold: float = 0.85

    def evaluate_step(self, current_confidence: float, external_load: float = 1.0) -> Dict[str, Any]:
        """
        [when₁ -> when₂] -> if / then / else for AI Agent Tool Execution.
        """
        self.coherence = max(0.0, self.coherence - (self.friction_per_step * external_load))

        # if: Readiness / confidence gate met -> Intentional materialization (then)
        if current_confidence >= self.confidence_threshold:
            return {
                "status": "EVENT_HORIZON_CROSSED",
                "branch": "then (Intentional Execution)",
                "result": self.primary_action(),
            }

        # when₂: Reckoning threshold reached before confidence aligned -> Forced fallback (else)
        if self.coherence <= self.reckoning_floor:
            return {
                "status": "EVENT_HORIZON_CROSSED",
                "branch": "else (Reckoning Fallback)",
                "result": self.fallback_action(),
            }

        # else (Uncertainty Gap): Stay in superposition; gather more context
        return {
            "status": "SUPERPOSITION_OPEN",
            "branch": "else (Buffer / Gather Context)",
            "remaining_coherence": round(self.coherence, 2),
        }


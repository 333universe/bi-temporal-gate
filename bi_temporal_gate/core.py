from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional


class GatePhase(Enum):
    DORMANT = "Pre-Origin (Unformed)"
    SUPERPOSITION = "Uncertainty Gap [when₁ -> when₂]"
    EVENT_HORIZON_CROSSED = "Materialized (Post-Phase Shift)"


@dataclass
class BiTemporalGate:
    """
    The Bi-Temporal Gate: [when₁ -> when₂] -> if / then / else

    Models how an unformed necessity enters the timeline (when₁), holds open
    possibilities in superposition while environmental decoherence erodes
    optionality, and crosses an irreversible phase-shift event horizon (when₂)
    where thought or wave potential collapses into concrete matter.
    """
    necessity: str
    superposition_states: List[str]
    coherence: float = 1.0              # 1.0 = pure superposition; 0.0 = forced reckoning
    decoherence_rate: float = 0.25      # Baseline environmental erosion per time step
    reckoning_threshold: float = 0.20   # Critical pressure boundary triggering when₂
    phase: GatePhase = GatePhase.DORMANT
    materialized_reality: Optional[str] = None
    timeline_log: List[str] = field(default_factory=list)

    def trigger_when_origin(self) -> str:
        """
        when₁ (Origin): The quiet moment a structural condition arises.
        Opens the Uncertainty Gap and holds potential outcomes in superposition.
        """
        self.phase = GatePhase.SUPERPOSITION
        entry = (
            f"[when₁ - Origin] Necessity detected: '{self.necessity}' | "
            f"Superposition open: {self.superposition_states}"
        )
        self.timeline_log.append(entry)
        return entry

    def advance_chronos(
        self,
        environmental_friction: float = 1.0,
        deliberate_observation: bool = False,
        readiness_aligned: bool = False,
    ) -> str:
        """
        Governs the Uncertainty Gap between when₁ and when₂.
        Applies environmental decoherence over time until either accumulated
        pressure (when₂) or intentional observation forces the gate.
        """
        if self.phase == GatePhase.DORMANT:
            self.trigger_when_origin()

        if self.phase == GatePhase.EVENT_HORIZON_CROSSED:
            return f"[Event Horizon Locked] Irreversible reality: {self.materialized_reality}"

        erosion = self.decoherence_rate * environmental_friction
        self.coherence = max(0.0, self.coherence - erosion)

        if self.coherence <= self.reckoning_threshold or deliberate_observation:
            return self._cross_event_horizon(readiness_aligned)

        entry = (
            f"[else - Uncertainty Gap] Coherence at {self.coherence:.2f}. "
            f"Superposition preserved; optionality remains fluid."
        )
        self.timeline_log.append(entry)
        return entry

    def _cross_event_horizon(self, readiness_aligned: bool) -> str:
        """
        [when₂ -> if / then / else]: The Phase Shift & Event Horizon.
        Collapses open superposition into a single, irreversible classical fact.
        """
        self.phase = GatePhase.EVENT_HORIZON_CROSSED

        if readiness_aligned:
            chosen = self.superposition_states[0]
            self.materialized_reality = f"[then - Materialized] Deliberate collapse into: '{chosen}'"
        else:
            fallback = (
                self.superposition_states[-1]
                if len(self.superposition_states) > 1
                else "Forced Structural Adaptation"
            )
            self.materialized_reality = f"[else - Forced Phase Shift] Decoherence forced: '{fallback}'"

        entry = f"[when₂ - Event Horizon] {self.materialized_reality}"
        self.timeline_log.append(entry)
        return entry


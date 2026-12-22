import pytest
from bi_temporal_gate import BiTemporalGate, AgentActionGate, GatePhase


def test_bi_temporal_gate_superposition_and_intentional_collapse():
    gate = BiTemporalGate(
        necessity="Scale database cluster",
        superposition_states=["Planned Sharding", "Read Replica Bridge", "Emergency Failover"],
        decoherence_rate=0.20,
        reckoning_threshold=0.20,
    )

    # when₁: Origin opens superposition
    origin_log = gate.trigger_when_origin()
    assert gate.phase == GatePhase.SUPERPOSITION
    assert "[when₁ - Origin]" in origin_log

    # else (Buffer): Coherence decays from 1.0 -> 0.80, stays in superposition
    step1 = gate.advance_chronos(environmental_friction=1.0, deliberate_observation=False)
    assert gate.phase == GatePhase.SUPERPOSITION
    assert "[else - Uncertainty Gap]" in step1
    assert gate.coherence == pytest.approx(0.80)

    # Deliberate observation with readiness aligned crosses Event Horizon -> then
    step2 = gate.advance_chronos(
        environmental_friction=1.0,
        deliberate_observation=True,
        readiness_aligned=True,
    )
    assert gate.phase == GatePhase.EVENT_HORIZON_CROSSED
    assert "[then - Materialized]" in step2
    assert "Planned Sharding" in step2

    # Once crossed, further ticks remain locked behind the Event Horizon
    locked = gate.advance_chronos(environmental_friction=5.0)
    assert "[Event Horizon Locked]" in locked


def test_bi_temporal_gate_forced_reckoning_fallback():
    gate = BiTemporalGate(
        necessity="API rate-limit exhaustion",
        superposition_states=["Graceful Throttling", "Circuit Breaker Trip"],
        decoherence_rate=0.45,
        reckoning_threshold=0.20,
    )

    gate.trigger_when_origin()
    gate.advance_chronos(environmental_friction=1.0)  # Coherence: 0.55
    forced = gate.advance_chronos(environmental_friction=1.0)  # Coherence: 0.10 <= 0.20 -> when₂

    assert gate.phase == GatePhase.EVENT_HORIZON_CROSSED
    assert "[else - Forced Phase Shift]" in forced
    assert "Circuit Breaker Trip" in forced


def test_agent_action_gate_guardrail():
    gate = AgentActionGate(
        intent="Deploy model weights",
        primary_action=lambda: "DEPLOYED_PRIMARY",
        fallback_action=lambda: "ESCALATED_TO_HUMAN",
        friction_per_step=0.25,
        confidence_threshold=0.85,
    )

    # Low confidence keeps tool execution in superposition
    res1 = gate.evaluate_step(current_confidence=0.50, external_load=1.0)
    assert res1["status"] == "SUPERPOSITION_OPEN"

    # High confidence crosses the if gate intentionally
    res2 = gate.evaluate_step(current_confidence=0.90, external_load=1.0)
    assert res2["status"] == "EVENT_HORIZON_CROSSED"
    assert res2["result"] == "DEPLOYED_PRIMARY"


from typing import TypedDict, Any
class MedicalState(TypedDict, total=False):
    topic: str
    node1_evidence: dict[str, Any]
    node2_systems: dict[str, Any]
    node3_diagnostics: dict[str, Any]
    node4_therapeutics: dict[str, Any]
    node5_assessment: dict[str, Any]
    node6_communication: dict[str, Any]
    node7_future_trial: dict[str, Any]

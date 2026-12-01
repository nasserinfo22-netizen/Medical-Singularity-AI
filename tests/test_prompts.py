from medical_singularity.prompts import NODE_INSTRUCTIONS
def test_seven_nodes_defined():
    assert len(NODE_INSTRUCTIONS)==7
from medical_singularity.prompts import (
    SYSTEM_PROMPT,
    NODE_INSTRUCTIONS,
)


def test_system_prompt_exists():
    assert isinstance(SYSTEM_PROMPT, str)
    assert len(SYSTEM_PROMPT.strip()) > 0


def test_all_seven_nodes_exist():
    expected_nodes = {
        "node1_evidence",
        "node2_systems",
        "node3_diagnostics",
        "node4_therapeutics",
        "node5_assessment",
        "node6_communication",
        "node7_future_trial",
    }

    assert set(NODE_INSTRUCTIONS.keys()) == expected_nodes


def test_all_node_instructions_are_nonempty():
    for instruction in NODE_INSTRUCTIONS.values():
        assert isinstance(instruction, str)
        assert len(instruction.strip()) > 0

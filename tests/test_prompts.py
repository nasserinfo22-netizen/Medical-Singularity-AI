from medical_singularity.prompts import NODE_INSTRUCTIONS, SYSTEM_PROMPT


EXPECTED_NODES = {
    "node1_evidence",
    "node2_systems",
    "node3_diagnostics",
    "node4_therapeutics",
    "node5_assessment",
    "node6_communication",
    "node7_future_trial",
}


def test_system_prompt_is_not_empty():
    assert SYSTEM_PROMPT.strip()


def test_all_seven_nodes_are_defined():
    assert set(NODE_INSTRUCTIONS) == EXPECTED_NODES


def test_all_node_instructions_are_nonempty():
    assert all(text.strip() for text in NODE_INSTRUCTIONS.values())

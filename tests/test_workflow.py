from medical_singularity.graph import build_graph, resume, run_first_two


def test_graph_pauses_after_layer_two_and_resumes(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "checkpoints.sqlite"))

    graph = build_graph()
    thread_id = "pytest-medical-singularity"

    first = run_first_two(graph, "test topic", thread_id)
    assert first["node1_evidence"]["content"]
    assert first["node2_systems"]["content"]
    assert "node3_diagnostics" not in first

    final = resume(graph, thread_id)
    expected = {
        "node1_evidence",
        "node2_systems",
        "node3_diagnostics",
        "node4_therapeutics",
        "node5_assessment",
        "node6_communication",
        "node7_future_trial",
    }
    assert expected.issubset(final.keys())

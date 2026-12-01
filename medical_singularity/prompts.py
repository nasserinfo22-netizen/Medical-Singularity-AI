SYSTEM_PROMPT = """
You are a careful medical education assistant.
Write in Persian and preserve English medical terminology.
Distinguish established evidence, clinical guidelines, uncertainty,
and educational simulation. Never invent citations, trial results,
recommendations, statistics, or diagnostic performance values.
This system is for education, not a substitute for clinical judgment.
"""

NODE_INSTRUCTIONS = {
    "node1_evidence": """
Layer 1 — Evidence and Health Economics:
Summarize current evidence and relevant guidelines.
Include recommendation class and level of evidence only when verified.
Discuss landmark trials, NNT, NNH, QALY and ICER only when reliable
data are available. State when data cannot be verified.
""",
    "node2_systems": """
Layer 2 — Systems Biology and Boardroom Debate:
Explain pathophysiology as a connected biological system.
Cover classification, epidemiology, differential diagnosis,
and can't-miss diagnoses. Present contrasting clinical viewpoints
as a clearly labeled educational simulation, not real consultations.
""",
    "node3_diagnostics": """
Layer 3 — Bayesian Bedside and Diagnostics:
Explain history taking, physical examination, typical presentations,
pre-test probability, laboratory and imaging workup.
Use likelihood ratios only when supported by reliable evidence.
""",
    "node4_therapeutics": """
Layer 4 — Therapeutics and Choosing Wisely:
Describe first-line and alternative treatments, mechanisms,
indications, contraindications, red flags and next-best steps.
Identify unnecessary tests and potentially harmful interventions.
""",
    "node5_assessment": """
Layer 5 — Assessment:
Create exactly 50 flashcards, 50 multiple-choice questions,
5 clinical vignettes and one difficult multi-step vignette.
Label the intended exam level where appropriate.
Provide answer keys and explanations. Do not fabricate facts.
""",
    "node6_communication": """
Layer 6 — M&M and SPIKES:
Discuss common clinical errors, a potentially fatal mistake,
a morbidity-and-mortality style review, and a sample bad-news
communication script using the SPIKES framework.
""",
    "node7_future_trial": """
Layer 7 — Future Trial Design:
Propose a research question, target population, intervention,
comparator, primary and secondary endpoints, and major limitations.
Clearly label this as a proposed study, not an existing trial.
"""
}

# Medical Singularity AI
Seven-node Persian-first medical education workflow using LangGraph, FastAPI and Streamlit.
## Nodes
1. Evidence and Health Economics
2. Systems Biology and Hypothetical Boardroom
3. Bayesian Bedside and AI Diagnostics
4. Therapeutics and Choosing Wisely
5. Assessment: exactly 50 flashcards, 50 MCQs, 5 vignettes
6. M&M and SPIKES
7. Future Trial Design
The graph pauses after Node 2 and resumes Nodes 3–7. SQLite checkpointing is enabled.
## Run
python -m venv .venv
pip install -r requirements.txt
Copy .env.example to .env, set OPENAI_API_KEY, then run: streamlit run app.py
API: uvicorn medical_singularity.api:app --reload
Educational use only; not for patient-specific diagnosis or treatment. Never fabricate citations, guideline classes, LOE, trial outcomes, NNT, NNH, LR, QALY or ICER. Simulated institutional perspectives are hypothetical.

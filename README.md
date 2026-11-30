# 🧭 CareerPath Advisor — Career Guidance Expert System

Python + Streamlit expert system that recommends careers from a user's interests, skills, personality, education, work preferences and goals.

| Requirement | Where |
|---|---|
| 100 rules | `knowledge_base.py` (R001–R100) |
| 300 assertions | `knowledge_base.py` (210 input + 40 derived + 50 career) |
| Inference engine | `engine.py` (forward chaining + certainty factors + explanation) |
| Natural-language interface | `nlp.py` + chat tab in `app.py` |

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
python check_kb.py      # verifies 100 rules / 300 assertions
```

## Upload to GitHub
1. Create a new repository on github.com (e.g. `career-expert-system`).
2. Upload **all files inside this folder** (keep `.streamlit/config.toml`), so `app.py` is in the repository root.

## Deploy on Streamlit Community Cloud
1. Go to https://share.streamlit.io and sign in with GitHub.
2. Click **Create app** → choose your repository, branch `main`, main file `app.py`.
3. Click **Deploy**. You get a public link.

## How it works
1. `nlp.py` finds keywords/synonyms in the user's sentences (with simple negation such as "I don't like…") → input facts.
2. `engine.py` repeats until nothing new is found: profile rules (R001–R040) → career rules (R041–R090) → evidence-boost rules (R091–R100).
3. Each rule has a certainty factor; several rules for one career combine as `CF = CF1 + CF2·(1 − CF1)`.
4. The app shows ranked careers with an inference trace (which rules fired and why).

## Customize (recommended: similarity between students is not allowed)
Edit the lists in `knowledge_base.py` and `careers_info.py` (add/rename careers, skills, rules), then run `python check_kb.py`.

*Guidance only — not a replacement for a human career counsellor.*

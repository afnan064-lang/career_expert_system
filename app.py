"""CareerPath Advisor - Career Guidance Expert System (Streamlit)."""
from html import escape

import pandas as pd
import streamlit as st

from engine import explain, infer, skills_to_build
from knowledge_base import (ASSERTIONS, CAREERS, CATEGORIES, INPUT_IDS_BY_CAT, RULES,
                            STAGE_NAMES, rule_stage, rule_text)
from nlp import extract

st.set_page_config(page_title="CareerPath Advisor", page_icon="🧭", layout="wide")

SAMPLES = [
    ("🤖 AI student", "I'm a BS AI student. I love artificial intelligence and machine learning, I know Python and statistics, I'm analytical and curious. I want to work remotely with a high salary and do a PhD."),
    ("🎨 Creative designer", "I love art and drawing, I'm creative and imaginative. I know Figma and Photoshop. I enjoy freelancing and want creative freedom."),
    ("🩺 Future doctor", "I did FSc Pre-Medical. I'm interested in medicine and biology, calm, responsible and empathetic. I want to help people and prefer working in a hospital."),
    ("🚀 Business starter", "I love business and entrepreneurship, I'm ambitious and a natural leader and willing to take risks. I want to be my own boss and earn a lot of money."),
    ("🛡️ Cyber guard", "I'm interested in cybersecurity and networking. I know Linux, Kali and Wireshark. I'm detail-oriented, curious and want to solve challenging problems."),
    ("🍎 Teacher", "I like teaching and I'm patient. I want to help society and mentor others. I prefer a stable government job with work-life balance."),
    ("🕌 Halal finance", "I'm interested in finance and accounting, I want halal-compliant work, and I'm good at Excel and budgeting."),
]

WELCOME = ("👋 **Welcome to CareerPath Advisor!**\n\nTell me about yourself in plain English — your **interests, skills, "
           "personality, education, work preferences and goals** — and I will suggest careers.\n\n"
           "Try: *\"I love programming and AI, I know Python, I'm curious and want to work remotely.\"*\n\n"
           "Or click one of the example profiles above. Type **reset** to start again.")

st.markdown("""
<style>
.hero{background:linear-gradient(135deg,#0f172a 0%,#0e7490 60%,#14b8a6 100%);padding:1.8rem 2.2rem;border-radius:18px;margin-bottom:1rem}
.hero h1{color:#ffffff !important;margin:0;font-size:2.3rem}
.hero p{color:#e0f2fe !important;margin:.4rem 0 .8rem 0;font-size:1.05rem}
.chip{display:inline-block;background:rgba(255,255,255,.18);color:#ffffff;padding:4px 14px;border-radius:999px;margin:3px 6px 3px 0;font-size:.85rem;font-weight:600}
.card{background:#ffffff;border:1px solid #cbd5e1;border-left:7px solid #0d9488;border-radius:14px;padding:1rem 1.3rem;margin:.9rem 0 .3rem 0;box-shadow:0 2px 8px rgba(15,23,42,.07)}
.card h3{margin:0 0 .4rem 0;color:#0f172a !important;font-size:1.3rem}
.card p{margin:.5rem 0 0 0;color:#334155 !important}
.rank{display:inline-block;background:#0f172a;color:#ffffff;border-radius:8px;padding:1px 9px;margin-right:8px;font-size:.95rem}
.pill{display:inline-block;background:#ccfbf1;color:#115e59;padding:2px 11px;border-radius:999px;font-size:.82rem;margin:2px 4px 2px 0;font-weight:700}
.bar{background:#e2e8f0;border-radius:999px;height:13px;overflow:hidden;margin-top:.5rem}
.bar>div{height:100%;background:linear-gradient(90deg,#14b8a6,#0e7490)}
.fact{display:inline-block;background:#e0f2fe;color:#075985;padding:2px 10px;border-radius:999px;font-size:.8rem;margin:2px 3px 2px 0}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------- state ----
for _p in CATEGORIES:
    st.session_state.setdefault(f"ms_{_p}", [])
st.session_state.setdefault("messages", [{"role": "assistant", "content": WELCOME}])


def get_facts():
    return [a for p in CATEGORIES for a in st.session_state.get(f"ms_{p}", [])]


def band(pct):
    return "Excellent match" if pct >= 75 else "Strong match" if pct >= 60 else "Good match" if pct >= 45 else "Possible match"


def reset_all():
    for p in CATEGORIES:
        st.session_state[f"ms_{p}"] = []
    st.session_state.messages = [{"role": "assistant", "content": WELCOME}]


def handle_message(text):
    """Natural-language interface: parse text -> add facts -> reply with top careers."""
    msgs = st.session_state.messages
    msgs.append({"role": "user", "content": text})
    low = text.strip().lower()
    if low in ("reset", "clear", "start over", "restart"):
        reset_all()
        return
    found, negated = extract(text)
    if not found:
        msgs.append({"role": "assistant", "content": (
            "🤔 I could not find interests, skills, goals or preferences in that message.\n\n"
            "Try sentences like: *\"I enjoy design, I know Figma, I'm creative and prefer working from home.\"*")})
        return
    for a in found:
        key = f"ms_{a.split('_')[0]}"
        if a not in st.session_state[key]:
            st.session_state[key] = st.session_state[key] + [a]
    facts = get_facts()
    result = infer(facts)
    understood = ", ".join(f"**{ASSERTIONS[a]['label']}**" for a in found)
    reply = f"✅ I understood: {understood}."
    if negated:
        reply += "\n\n🚫 Ignored (you said you do not): " + ", ".join(ASSERTIONS[a]["label"] for a in negated)
    if result["ranked"]:
        reply += "\n\n🧭 **Top matches so far**\n"
        for i, (cid, sc) in enumerate(result["ranked"][:3], 1):
            t, e, _, _ = CAREERS[cid]
            reply += f"\n{i}. {e} **{t}** — {round(sc * 100)}% ({band(round(sc * 100)).lower()})"
        reply += "\n\nOpen the **🏆 My Results** tab for the full list and the reasoning."
    else:
        reply += "\n\nI need a little more information to suggest careers — tell me about your skills, personality or goals."
    if len(facts) < 6:
        reply += "\n\n💡 The more you tell me, the better my advice."
    msgs.append({"role": "assistant", "content": reply})


def card_html(rank, cid, score):
    title, emoji, summary, _ = CAREERS[cid]
    pct = round(score * 100)
    return (f'<div class="card"><h3><span class="rank">#{rank}</span>{emoji} {escape(title)}</h3>'
            f'<span class="pill">{band(pct)} · {pct}%</span>'
            f'<div class="bar"><div style="width:{pct}%"></div></div><p>{escape(summary)}</p></div>')


# ----------------------------------------------------------------- hero ----
st.markdown(f"""
<div class="hero"><h1>🧭 CareerPath Advisor</h1>
<p>An expert system that guides you to the right career — just describe yourself in plain English.</p>
<span class="chip">📏 {len(RULES)} rules</span><span class="chip">📌 {len(ASSERTIONS)} assertions</span>
<span class="chip">🎯 {len(CAREERS)} careers</span><span class="chip">⚙️ Forward-chaining inference</span>
<span class="chip">💬 Natural-language chat</span></div>
""", unsafe_allow_html=True)

tab_chat, tab_form, tab_res, tab_kb, tab_about = st.tabs(
    ["💬 Chat Advisor", "📝 Guided Questionnaire", "🏆 My Results", "📚 Knowledge Base", "ℹ️ About"])

# ------------------------------------------------------------ chat tab -----
with tab_chat:
    st.markdown("**Quick start — pick an example profile or type your own:**")
    cols = st.columns(4)
    for i, (name, text) in enumerate(SAMPLES):
        cols[i % 4].button(name, key=f"sample_{i}", on_click=handle_message, args=(text,))
    box = st.container()
    prompt = st.chat_input("Describe your interests, skills, personality, goals…")
    if prompt:
        handle_message(prompt)
    with box:
        for m in st.session_state.messages:
            with st.chat_message(m["role"]):
                st.markdown(m["content"])

# ------------------------------------------------------ questionnaire tab --
with tab_form:
    st.markdown("Tick everything that describes you. Facts found in the chat also appear here, so you can fix or add anything.")
    for p, meta in CATEGORIES.items():
        st.multiselect(f"{meta['emoji']} {meta['title']}", options=INPUT_IDS_BY_CAT[p],
                       format_func=lambda a: ASSERTIONS[a]["label"], key=f"ms_{p}",
                       placeholder="Choose options")

# ---------------------------------------------------------- results tab ----
with tab_res:
    facts = get_facts()
    if not facts:
        st.info("No information yet. Use the **Chat Advisor** or the **Guided Questionnaire** first.")
    else:
        result = infer(facts)
        c1, c2, c3 = st.columns(3)
        c1.metric("Facts you gave", len(facts))
        c2.metric("Rules fired", len(result["fired"]))
        c3.metric("Careers matched", len(result["ranked"]))
        if not result["ranked"]:
            st.warning("No career reached the minimum certainty yet. Add more skills, interests or goals.")
        for rank, (cid, score) in enumerate(result["ranked"][:10], 1):
            st.markdown(card_html(rank, cid, score), unsafe_allow_html=True)
            with st.expander("Why this career? · study path · skills to build"):
                st.markdown(f"**🛣️ Path:** {CAREERS[cid][3]}")
                lacking = skills_to_build(cid, facts)
                if lacking:
                    st.markdown("**📚 Skills worth building:** " + ", ".join(lacking))
                st.markdown("**🧠 Inference trace (rules that fired):**")
                for depth, rule, info in explain(cid, result):
                    because = ", ".join(ASSERTIONS[a]["label"] for a in list(rule.needs) + info["hits"])
                    st.markdown(f"{'    ' * depth}- `{rule.id}` → *{ASSERTIONS[rule.then]['text']}* "
                                f"({round(info['value'] * 100)}%) because: {because}")
        st.caption("Match % is the combined certainty of all rules supporting a career. This is guidance, not a final decision.")

# ----------------------------------------------------------- KB tab --------
with tab_kb:
    view = st.radio("Show", [f"Rules ({len(RULES)})", f"Assertions ({len(ASSERTIONS)})"], horizontal=True)
    query = st.text_input("🔎 Search", placeholder="e.g. python, doctor, R045")
    if view.startswith("Rules"):
        df = pd.DataFrame([{"ID": r.id, "Stage": STAGE_NAMES[rule_stage(r)], "Rule": rule_text(r), "CF": r.cf} for r in RULES])
        name = "rules.csv"
    else:
        df = pd.DataFrame([{"ID": a, "Type": v["type"], "Statement": v["text"]} for a, v in ASSERTIONS.items()])
        name = "assertions.csv"
    if query:
        mask = df.apply(lambda row: row.astype(str).str.contains(query, case=False, regex=False).any(), axis=1)
        df = df[mask]
    st.dataframe(df, hide_index=True, height=520)
    st.download_button(f"⬇️ Download {name}", df.to_csv(index=False), name, "text/csv")

# ---------------------------------------------------------- about tab ------
with tab_about:
    st.markdown(f"""
### How it works
1. **Natural-language interface** – your sentences are scanned for keywords/synonyms (with simple negation handling such as *"I don't like…"*) and turned into **facts**.
2. **Knowledge base** – **{len(ASSERTIONS)} assertions** (210 input facts, 40 derived profiles, 50 career conclusions) and **{len(RULES)} IF-THEN rules**.
3. **Inference engine** – **forward chaining**: facts → profile rules → career rules → evidence-boost rules, repeated until nothing new is found.
4. **Certainty factors** – each rule has a confidence; several rules for the same career are combined with `CF = CF1 + CF2 × (1 − CF1)`.
5. **Explanation** – every recommendation shows the rules that fired (inference trace).

### Rule layers
| Layer | Rules | Example |
|---|---|---|
| 1 · Build profile | R001–R040 | likes AI + knows Python → *AI-minded profile* |
| 2 · Match career | R041–R090 | AI-minded + coder profile → *AI / ML Engineer* |
| 3 · Boost evidence | R091–R100 | BS AI + AI-minded → stronger *AI / ML Engineer* |

*Disclaimer: this tool gives general guidance only. Talk to a teacher, mentor or career counsellor before big decisions.*
""")

# ------------------------------------------------------------- sidebar -----
with st.sidebar:
    st.markdown("## 🧭 CareerPath Advisor")
    a, b = st.columns(2)
    a.metric("Rules", len(RULES))
    b.metric("Assertions", len(ASSERTIONS))
    st.markdown("### 👤 Your profile")
    any_fact = False
    for p, meta in CATEGORIES.items():
        items = st.session_state.get(f"ms_{p}", [])
        if items:
            any_fact = True
            st.markdown(f"**{meta['emoji']} {meta['title']}**")
            st.markdown("".join(f'<span class="fact">{escape(ASSERTIONS[a]["label"])}</span>' for a in items),
                        unsafe_allow_html=True)
    if not any_fact:
        st.caption("Nothing yet — start chatting!")
    st.button("🔄 Reset everything", on_click=reset_all)

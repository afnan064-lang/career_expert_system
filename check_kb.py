"""Run:  python check_kb.py   -> verifies the knowledge base requirements."""
from collections import Counter
from knowledge_base import ASSERTIONS, RULES, validate

problems = validate()
print("Rules       :", len(RULES), "(need 100)")
print("Assertions  :", len(ASSERTIONS), "(need 300)")
print("By type     :", dict(Counter(a["type"] for a in ASSERTIONS.values())))
print("Problems    :", problems or "none")
assert len(RULES) >= 100 and len(ASSERTIONS) >= 300 and not problems
print("OK - knowledge base meets the assignment requirements.")

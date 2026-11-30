"""Natural-language interface: turns free text into facts (assertions)."""
import re
from knowledge_base import KEYWORDS

NEGATION = re.compile(r"\b(not|no|never|don't|dont|doesn't|hate|hates|dislike|avoid|without|can't|cannot)\b")
# clause boundaries: sentence end, comma, semicolon, "but", "however", "except"
CLAUSE = re.compile(r"[.!?](?=\s|$)|[,;\n]|\bbut\b|\bhowever\b|\bexcept\b")


def _pattern(keyword):
    kw = re.escape(keyword.lower().strip())
    if len(keyword.strip()) <= 3:                      # short words: exact match only
        return re.compile(rf"(?<!\w){kw}(?!\w)")
    return re.compile(rf"(?<!\w){kw}\w*")              # longer: allow endings (program -> programming)


_PATTERNS = [(aid, _pattern(k)) for aid, kws in KEYWORDS.items() for k in kws]


def extract(text):
    """Return (found_ids, negated_ids) from a sentence or paragraph."""
    text = text.lower().replace("’", "'")
    found, negated = [], []
    for clause in CLAUSE.split(text):
        for aid, pat in _PATTERNS:
            m = pat.search(clause)
            if not m:
                continue
            if NEGATION.search(clause[:m.start()]):
                if aid not in negated:
                    negated.append(aid)
            elif aid not in found:
                found.append(aid)
    found = [a for a in found]
    negated = [a for a in negated if a not in found]
    return found, negated

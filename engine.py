"""Inference engine: forward chaining with certainty factors (CF)."""
from knowledge_base import RULES, ASSERTIONS, CAREERS, INPUT_IDS

MIN_SCORE = 0.30  # careers below this certainty are not shown


def _evaluate(rule, cf):
    """Return {'value', 'hits'} if the rule fires with the current facts, else None."""
    if any(cf.get(a, 0) <= 0 for a in rule.needs):
        return None
    hits = [a for a in rule.any_of if cf.get(a, 0) > 0]
    if len(hits) < rule.k:
        return None
    used = list(rule.needs) + hits
    premise = min(cf[a] for a in used) if used else 1.0
    # more supporting evidence -> stronger conclusion
    factor = 0.7 + 0.3 * len(hits) / len(rule.any_of) if rule.any_of else 1.0
    return {"value": round(rule.cf * premise * factor, 4), "hits": hits}


def infer(facts):
    """Forward chaining until no new knowledge is produced.

    facts: iterable of input assertion ids.
    Returns {'cf': certainty of every known assertion,
             'fired': {rule_id: {...}}, 'ranked': [(career_id, score), ...]}
    """
    base = {f: 1.0 for f in facts if f in INPUT_IDS}
    cf, fired = dict(base), {}
    for _ in range(20):                      # repeat until stable (fixpoint)
        fired, new = {}, dict(base)
        for rule in RULES:
            out = _evaluate(rule, cf)
            if out:
                fired[rule.id] = out
                old = new.get(rule.then, 0.0)
                new[rule.then] = round(old + out["value"] * (1 - old), 4)  # combine CFs
        if new == cf:
            break
        cf = new
    ranked = sorted(((c, cf[c]) for c in CAREERS if cf.get(c, 0) >= MIN_SCORE), key=lambda x: -x[1])
    return {"cf": cf, "fired": fired, "ranked": ranked}


def explain(concl, result, depth=0, seen=None):
    """Inference trace: list of (depth, rule, fired-info) that support `concl`."""
    seen = seen if seen is not None else set()
    lines = []
    for rule in RULES:
        if rule.then == concl and rule.id in result["fired"]:
            info = result["fired"][rule.id]
            lines.append((depth, rule, info))
            for p in list(rule.needs) + info["hits"]:
                if p.startswith("d_") and p not in seen:
                    seen.add(p)
                    lines += explain(p, result, depth + 1, seen)
    return lines


def skills_to_build(cid, facts, limit=5):
    """Skills mentioned in this career's rules that the user does not have yet."""
    out = []
    for rule in RULES:
        if rule.then == cid:
            for a in list(rule.needs) + list(rule.any_of):
                if a.startswith("sk_") and a not in facts and a not in out:
                    out.append(a)
    return [ASSERTIONS[a]["label"] for a in out[:limit]]

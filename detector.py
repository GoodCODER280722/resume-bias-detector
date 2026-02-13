import re
from typing import Dict, List, Any
from config import SENSITIVE_PATTERNS, GENDER_CODED_LANGUAGE, RISK_SCORING


def _find_matches(text: str, rule: str, pattern: str) -> List[str]:
    matches = re.findall(pattern, text, flags=re.IGNORECASE)
    if not matches:
        return []
    # Flatten tuples from regex groups
    flattened = []
    for m in matches:
        if isinstance(m, tuple):
            flattened.append("".join([x for x in m if x]))
        else:
            flattened.append(m)
    # De-dup while preserving order
    seen = set()
    out = []
    for x in flattened:
        x = str(x).strip()
        if x and x.lower() not in seen:
            seen.add(x.lower())
            out.append(x)
    return out[:8]


def detect_bias_risks(resume_text: str) -> Dict[str, Any]:
    text = resume_text or ""
    flags: List[Dict[str, Any]] = []

    rule_sets = SENSITIVE_PATTERNS + GENDER_CODED_LANGUAGE
    for item in rule_sets:
        matches = _find_matches(text, item["rule"], item["pattern"])
        if matches:
            flags.append({
                "rule": item["rule"],
                "label": item["label"],
                "evidence": matches
            })

    # Risk level
    rules_hit = {f["rule"] for f in flags}
    score = 0
    for r in rules_hit:
        if r in RISK_SCORING["critical_rules"]:
            score += 4
        elif r in RISK_SCORING["high_rules"]:
            score += 3
        elif r in RISK_SCORING["medium_rules"]:
            score += 2
        elif r in RISK_SCORING["low_rules"]:
            score += 1

    if score >= 6:
        risk_level = "High"
    elif score >= 3:
        risk_level = "Medium"
    elif score >= 1:
        risk_level = "Low"
    else:
        risk_level = "None"

    recommendations = []
    if "full_address" in rules_hit or "zip_code" in rules_hit or "city_state" in rules_hit:
        recommendations.append("Remove full address/ZIP; keep only city/region if needed (or omit entirely).")
    if "age_proxy" in rules_hit:
        recommendations.append("Remove graduation years and any year-based age signals unless explicitly required.")
    if "image_url" in rules_hit or "photo_link" in rules_hit:
        recommendations.append("Remove headshot/photo links to support unbiased screening.")
    if "gendered_terms" in rules_hit or "marital_parental" in rules_hit:
        recommendations.append("Remove personal status references that are not job-relevant.")
    if "citizenship" in rules_hit:
        recommendations.append("Keep work authorization wording only if the job explicitly requires it.")

    return {
        "risk_level": risk_level,
        "score": score,
        "flags": flags,
        "recommendations": recommendations,
    }

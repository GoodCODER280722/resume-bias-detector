import re
from typing import Tuple

EMAIL_RE = r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b"
PHONE_RE = r"\b(\+?1[\s.-]?)?(\(?\d{3}\)?[\s.-]?)\d{3}[\s.-]?\d{4}\b"
URL_RE = r"https?://\S+"
YEAR_RE = r"\b(19|20)\d{2}\b"


def anonymize_resume(text: str) -> Tuple[str, list]:
    changes = []
    out = text

    out2, n = re.subn(EMAIL_RE, "[REDACTED_EMAIL]", out)
    if n: changes.append(f"Redacted {n} email(s).")
    out = out2

    out2, n = re.subn(PHONE_RE, "[REDACTED_PHONE]", out)
    if n: changes.append(f"Redacted {n} phone number(s).")
    out = out2

    out2, n = re.subn(URL_RE, "[REDACTED_URL]", out)
    if n: changes.append(f"Redacted {n} URL(s).")
    out = out2

    out2, n = re.subn(YEAR_RE, "[REDACTED_YEAR]", out)
    if n: changes.append(f"Redacted {n} year(s).")
    out = out2

    return out, changes

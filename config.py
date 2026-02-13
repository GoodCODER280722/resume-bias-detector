# High-signal things that can introduce bias in screening
SENSITIVE_PATTERNS = [
    # Age proxies
    {"rule": "age_proxy", "pattern": r"\b(19|20)\d{2}\b", "label": "Contains a year (possible age proxy)."},
    {"rule": "age_proxy", "pattern": r"\b(age|years old)\b", "label": "Contains explicit age wording."},

    # Location proxies
    {"rule": "full_address", "pattern": r"\b\d{1,6}\s+\w+(\s+\w+){0,4}\s+(st|street|ave|avenue|rd|road|blvd|boulevard|ln|lane|dr|drive)\b", "label": "Contains street address (location bias risk)."},
    {"rule": "zip_code", "pattern": r"\b\d{5}(-\d{4})?\b", "label": "Contains ZIP code (location bias risk)."},
    {"rule": "city_state", "pattern": r"\b[A-Z][a-z]+,\s?[A-Z]{2}\b", "label": "Contains City, ST (location bias risk)."},
    
    # Photos / appearance
    {"rule": "photo_link", "pattern": r"\b(headshot|photo|portrait)\b", "label": "Mentions headshot/photo (appearance bias risk)."},
    {"rule": "image_url", "pattern": r"https?://\S+\.(jpg|jpeg|png|webp)\b", "label": "Contains image link (appearance bias risk)."},

    # Demographics / personal status
    {"rule": "gendered_terms", "pattern": r"\b(he/him|she/her|husband|wife|mother|father)\b", "label": "Contains gendered/personal-status terms."},
    {"rule": "marital_parental", "pattern": r"\b(married|single|divorced|kids|children|parent)\b", "label": "Contains marital/parental terms."},

    # Immigration/citizenship phrasing (not always bad, but often misused)
    {"rule": "citizenship", "pattern": r"\b(citizen|citizenship|visa|h-1b|h1b|green card|work authorization)\b", "label": "Contains citizenship/authorization wording (ensure job-relevant)."},
]

# Words that can skew tone (optional)
GENDER_CODED_LANGUAGE = [
    {"rule": "gender_coded_masc", "pattern": r"\b(rockstar|ninja|dominant|aggressive)\b", "label": "Potentially gender-coded language (masculine-coded)."},
    {"rule": "gender_coded_fem", "pattern": r"\b(supportive|nurturing|empathetic)\b", "label": "Potentially gender-coded language (feminine-coded)."},
]

RISK_SCORING = {
    "critical_rules": {"full_address", "image_url"},
    "high_rules": {"zip_code", "age_proxy", "photo_link"},
    "medium_rules": {"city_state", "citizenship", "gendered_terms", "marital_parental"},
    "low_rules": {"gender_coded_masc", "gender_coded_fem"},
}

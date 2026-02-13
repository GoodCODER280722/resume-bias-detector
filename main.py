import argparse
import json
from datetime import datetime, UTC
from pathlib import Path

from detector import detect_bias_risks
from anonymizer import anonymize_resume


def read_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def collect_pasted_input() -> str:
    print("Paste resume text. Press Enter twice to submit:\n")
    lines = []
    empty_count = 0
    while True:
        line = input()
        if line.strip() == "":
            empty_count += 1
            if empty_count >= 2:
                break
        else:
            empty_count = 0
            lines.append(line)
    return "\n".join(lines)


def save_report(report: dict) -> str:
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)
    ts = datetime.now(UTC).strftime("%Y%m%d_%H%M%S")
    path = reports_dir / f"bias_report_{ts}.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    return str(path)


def main():
    parser = argparse.ArgumentParser(description="Resume Bias Detector (Mock Mode) - flags bias risk signals and can anonymize resume text.")
    parser.add_argument("--file", "-f", help="Path to a .txt resume file.")
    parser.add_argument("--anonymize", action="store_true", help="Also output an anonymized resume text in the report.")
    args = parser.parse_args()

    if args.file:
        resume_text = read_text(args.file)
    else:
        resume_text = collect_pasted_input()

    findings = detect_bias_risks(resume_text)

    report = {
        "meta": {"timestamp": datetime.now(UTC).isoformat()},
        "findings": findings,
    }

    if args.anonymize:
        anon_text, changes = anonymize_resume(resume_text)
        report["anonymized_resume"] = anon_text
        report["anonymization_changes"] = changes

    print("\n--- Bias Risk Report ---")
    print("Risk Level:", findings["risk_level"])
    print("Score:", findings["score"])
    if findings["flags"]:
        print("\nFlags:")
        for f in findings["flags"]:
            print(f"- [{f['rule']}] {f['label']} | evidence: {', '.join(map(str, f['evidence']))}")
    else:
        print("\nNo flags detected.")

    if findings["recommendations"]:
        print("\nRecommendations:")
        for r in findings["recommendations"]:
            print("-", r)

    saved = save_report(report)
    print("\nSaved report:", saved)


if __name__ == "__main__":
    main()

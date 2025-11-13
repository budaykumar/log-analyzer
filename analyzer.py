import re
import json
from collections import Counter, defaultdict

LEVELS = ["ERROR", "WARNING", "INFO", "DEBUG"]

def parse_line(line):
    for lvl in LEVELS:
        if lvl in line:
            return lvl, line.strip()
    return "UNKNOWN", line.strip()

def analyze_log(file_path):
    counts = Counter()
    messages = defaultdict(int)
    log_samples = defaultdict(list)

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            lvl, text = parse_line(line)
            counts[lvl] += 1
            clean_msg = re.sub(r'^\d{4}-\d{2}-\d{2}.*? ', '', text)
            messages[clean_msg] += 1
            log_samples[lvl].append(clean_msg)

    report = {
        "counts": dict(counts),
        "top_messages": Counter(messages).most_common(5),
        "sample_logs": {lvl: log_samples[lvl][:3] for lvl in log_samples}
    }

    with open("report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print("✔ Log analysis complete! Report saved as report.json")

# Run the analyzer
analyze_log("sample.log")

import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parents[2]
LOG_FILE = BASE_DIR / "logs" / "audit_log.jsonl"


def log_agent_run(application_id: str, decision: dict, response: str):
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    log_record = {
        "timestamp": datetime.now().isoformat(),
        "application_id": application_id,
        "recommendation": decision.get("recommendation"),
        "risk_level": decision.get("risk_level"),
        "risk_flags": decision.get("risk_flags"),
        "human_review_required": decision.get("human_review_required"),
        "response_preview": response[:500],
    }

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(log_record) + "\n")
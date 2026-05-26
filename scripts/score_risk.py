#!/usr/bin/env python3
"""
Score a skill-risk.yaml file.

Usage:
  python scripts/score_risk.py path/to/skill-risk.yaml

This script is intentionally simple and dependency-light.
It uses PyYAML if available. Install with: pip install pyyaml
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

try:
    import yaml  # type: ignore
except ImportError:
    print("PyYAML is required. Install it with: pip install pyyaml", file=sys.stderr)
    sys.exit(1)

SOURCE_SCORES = {
    "official_builtin": -20,
    "official_plugin": -20,
    "github_open_source": 15,
    "third_party_skill": 20,
    "self_written": 5,
    "npm_package": 15,
    "pip_package": 15,
    "brew_package": 10,
    "commercial_saas": 10,
    "unknown": 30,
}

PERMISSION_SCORES = {
    "executes_commands": 30,
    "installs_dependencies": 25,
    "reads_local_files": 20,
    "writes_local_files": 25,
    "deletes_files": 35,
    "network_access": 20,
    "requires_api_key": 20,
    "handles_personal_data": 25,
    "handles_credentials": 45,
    "auto_login_or_post": 40,
    "sends_messages_or_emails": 40,
    "performs_crawling": 35,
    "uses_long_term_memory": 25,
    "syncs_to_remote_git": 25,
    "changes_agent_config": 25,
}


def load_yaml(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    if not isinstance(data, dict):
        raise ValueError("YAML root must be a mapping/object")
    return data


def score_skill(data: Dict[str, Any]) -> Tuple[int, str, List[str]]:
    score = 0
    reasons: List[str] = []

    source_type = str(data.get("source_type", "unknown"))
    source_score = SOURCE_SCORES.get(source_type, 30)
    score += source_score
    if source_score > 0:
        reasons.append(f"source:{source_type}+{source_score}")
    elif source_score < 0:
        reasons.append(f"source:{source_type}{source_score}")

    permissions = data.get("permissions", {}) or {}
    if not isinstance(permissions, dict):
        permissions = {}

    text_only = True
    for key, value in permissions.items():
        if bool(value):
            text_only = False
            add = PERMISSION_SCORES.get(key, 10)
            score += add
            reasons.append(f"permission:{key}+{add}")

    if text_only:
        score -= 20
        reasons.append("text_only_no_sensitive_permissions-20")

    tested_status = str(data.get("tested_status", "not_tested"))
    if tested_status == "tested_ok":
        score -= 15
        reasons.append("tested_ok-15")

    score = max(0, min(100, score))

    if score <= 20:
        level = "low"
    elif score <= 50:
        level = "medium"
    else:
        level = "high"

    return score, level, reasons


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python scripts/score_risk.py path/to/skill-risk.yaml", file=sys.stderr)
        sys.exit(2)

    path = Path(sys.argv[1])
    data = load_yaml(path)
    score, level, reasons = score_skill(data)

    data["risk_score"] = score
    data["risk_level"] = level
    data["risk_reasons"] = reasons

    print(yaml.safe_dump(data, allow_unicode=True, sort_keys=False))


if __name__ == "__main__":
    main()

"""Process pin beats brief; brief beats model improvisation."""

from typing import Any

PROCESS_HIERARCHY_CONTRACT = {
    "version": "motion-process-hierarchy-v1",
    "rules": (
        "Ordem de autoridade: (1) contratos/gates pinados do processo, (2) creative_brief "
        "congelado da identity ACTIVE, (3) modelo. O modelo não relaxa gate, não troca identity, "
        "não inventa evidência do cliente nem style fora do envelope. Adjetivos no brief não "
        "desculpam MOTION_* fail-closed."
    ),
}


def hierarchy_enabled(context: dict[str, Any]) -> bool:
    contract = context.get("process_hierarchy_contract")
    return bool(contract and contract.get("version") == PROCESS_HIERARCHY_CONTRACT["version"])


def hierarchy_prompt(context: dict[str, Any]) -> str:
    if not hierarchy_enabled(context):
        return ""
    rules = PROCESS_HIERARCHY_CONTRACT["rules"]
    text = rules if isinstance(rules, str) else " ".join(rules)
    return " " + text

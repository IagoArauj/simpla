"""Metadados de workflows versionados, sem depender dos schemas de execução."""

LEVELS = ("simple", "moderate", "aggressive")


def workflow_metadata(manifest: dict) -> dict:
    """Lê a configuração efetiva e eventuais metadados explícitos da run."""
    effective = manifest["effective_config"].get("workflow", {})
    explicit = manifest.get("workflow", {})
    if not isinstance(effective, dict) or not isinstance(explicit, dict):
        raise ValueError("workflow inválido no manifesto")
    return {**effective, **explicit}


def configured_branches(workflow: dict) -> list[str] | None:
    """None indica manifesto legado sem configuração conhecida de branches."""
    configured = workflow.get("branches")
    if configured is None:
        return None
    if not isinstance(configured, list):
        raise ValueError("branches inválidas na configuração")
    branches = []
    for branch in configured:
        branch_id = branch.get("branch_id") if isinstance(branch, dict) else branch
        if type(branch_id) not in (str, int) or not str(branch_id).strip():
            raise ValueError("branch_id inválido na configuração")
        branches.append(str(branch_id).strip())
    if len(branches) != len(set(branches)):
        raise ValueError("branch_id duplicado na configuração")
    return branches

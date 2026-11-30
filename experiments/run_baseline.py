"""Execute o baseline no mesmo pipeline LangGraph do SIMPLA."""
from pathlib import Path
import sys

# Também permite `python experiments/run_baseline.py` sem instalar o projeto.
if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.schemas import WorkflowType
from main import main


if __name__ == "__main__":
    main(default_config="configs/baseline_porsimplessent.yaml",
         required_workflow=WorkflowType.SINGLEAGENT)

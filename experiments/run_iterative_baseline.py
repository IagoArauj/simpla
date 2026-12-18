"""Execute o baseline com autorrevisão, sem analisador nem avaliador."""
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.schemas import WorkflowType
from main import main


if __name__ == "__main__":
    main(default_config="configs/baseline_iterative_porsimplessent_gptoss.yaml",
         required_workflow=WorkflowType.SINGLEAGENT_ITERATIVE)

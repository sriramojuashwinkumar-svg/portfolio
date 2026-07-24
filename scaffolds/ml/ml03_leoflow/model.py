from typing import Dict, Any
from ..common.base import InferenceResult


class LeoFlowOptimizerModel:
    def predict(self, payload: Dict[str, Any]) -> InferenceResult:
        util = float(payload.get("utilization", 0.78))
        label = "OPTIMAL" if util > 0.8 else "GOOD" if util > 0.6 else "DEGRADED"
        return InferenceResult(score=util, label=label, meta={"system": "ML-03"})

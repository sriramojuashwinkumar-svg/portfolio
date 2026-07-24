from typing import Dict, Any
from ..common.base import InferenceResult


class OffshoreAeroGridModel:
    def predict(self, payload: Dict[str, Any]) -> InferenceResult:
        delay_risk = float(payload.get("delay_risk", 0.4))
        label = "HIGH_DELAY" if delay_risk > 0.7 else "MANAGEABLE" if delay_risk > 0.35 else "ON_TRACK"
        return InferenceResult(score=delay_risk, label=label, meta={"system": "ML-05"})

from typing import Dict, Any
from ..common.base import InferenceResult


class RadShieldForecastModel:
    def predict(self, payload: Dict[str, Any]) -> InferenceResult:
        risk = float(payload.get("rad_risk", 0.35))
        label = "ALERT" if risk > 0.65 else "WATCH" if risk > 0.35 else "NOMINAL"
        return InferenceResult(score=risk, label=label, meta={"system": "ML-02"})

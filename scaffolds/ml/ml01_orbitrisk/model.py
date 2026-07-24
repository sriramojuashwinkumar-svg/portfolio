from typing import Any, Dict
from ..common.base import InferenceResult


class OrbitRiskModel:
    def predict(self, payload: Dict[str, Any]) -> InferenceResult:
        # TODO: wire tabular model from selected OSS baseline
        score = float(payload.get("mock_score", 0.42))
        label = "HIGH" if score >= 0.7 else "MEDIUM" if score >= 0.4 else "LOW"
        return InferenceResult(score=score, label=label, meta={"system": "ML-01"})

from typing import Dict, Any


class RadShieldQuantumAdapter:
    def is_available(self) -> bool:
        return False

    def enhance(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        out = dict(payload)
        out["optimized_threshold_policy"] = "qaoa-candidate"
        return out

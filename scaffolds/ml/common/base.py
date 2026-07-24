from dataclasses import dataclass
from typing import Any, Dict, Protocol


@dataclass
class InferenceResult:
    score: float
    label: str
    meta: Dict[str, Any]


class ClassicalModel(Protocol):
    def predict(self, payload: Dict[str, Any]) -> InferenceResult:
        ...


class QuantumAdapter(Protocol):
    def is_available(self) -> bool:
        ...

    def enhance(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        ...


class MLSystem:
    def __init__(self, classical: ClassicalModel, quantum: QuantumAdapter):
        self.classical = classical
        self.quantum = quantum

    def infer(self, payload: Dict[str, Any]) -> InferenceResult:
        data = payload
        quantum_used = False

        if self.quantum.is_available():
            data = self.quantum.enhance(payload)
            quantum_used = True

        result = self.classical.predict(data)
        result.meta["quantum_used"] = quantum_used
        return result

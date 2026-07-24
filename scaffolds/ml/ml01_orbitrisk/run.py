from scaffolds.ml.common.base import MLSystem
from scaffolds.ml.ml01_orbitrisk.model import OrbitRiskModel
from scaffolds.ml.ml01_orbitrisk.quantum_adapter import OrbitRiskQuantumAdapter


def build_system() -> MLSystem:
    return MLSystem(classical=OrbitRiskModel(), quantum=OrbitRiskQuantumAdapter())


if __name__ == "__main__":
    system = build_system()
    out = system.infer({"mock_score": 0.83})
    print(out)

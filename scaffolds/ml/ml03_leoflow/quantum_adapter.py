class LeoFlowQuantumAdapter:
    def is_available(self) -> bool:
        return False

    def enhance(self, payload):
        payload = dict(payload)
        payload["quantum_scheduler_hint"] = True
        return payload

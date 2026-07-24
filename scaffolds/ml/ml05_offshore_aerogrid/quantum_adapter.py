class OffshoreAeroGridQuantumAdapter:
    def is_available(self) -> bool:
        return False

    def enhance(self, payload):
        payload = dict(payload)
        payload["quantum_route_plan"] = "candidate"
        return payload

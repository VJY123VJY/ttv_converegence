from contracts.execution import TantraExecutionContract

class ExternalGenerator:
    def __init__(self):
        pass

    def generate(self, contract: TantraExecutionContract):
        print(f"[EXTERNAL_GEN] Requesting external generation for {contract.execution_id}")
        
        artifact = {
            "type": "mp4",
            "source": "external_api",
            "url": "mock_external_video.mp4",
            "metadata": {"quality": "high"},
            "contract": contract.to_dict()
        }
        
        return artifact

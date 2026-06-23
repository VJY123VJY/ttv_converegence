from contracts.execution import TantraExecutionContract
from engine.router import EngineRouter
from evaluation.rl_framework import RLEvaluator
import json

class TtvExecutor:
    def __init__(self):
        self.router = EngineRouter()
        self.evaluator = RLEvaluator()

    def execute(self, prompt: str, engine_preference: str = "auto"):
        print("[TTV_EXEC] Received invocation request.")
        
        # 1. Establish deterministic contract (UNIGURU -> Core -> Sarathi -> TTV)
        contract = TantraExecutionContract(prompt=prompt, engine_preference=engine_preference)
        print(f"[TTV_EXEC] Contract established. ID: {contract.execution_id}")

        # 2. Engine Routing
        artifact = self.router.route(contract)

        # 3. RL Evaluation
        evaluation = self.evaluator.evaluate(artifact, contract.to_dict())

        # 4. Bucket / Observability (Mocked output)
        trace_record = {
            "contract": contract.to_dict(),
            "artifact": artifact,
            "evaluation": evaluation
        }
        
        self._write_evidence(trace_record)
        
        print("[TTV_EXEC] Execution complete. Trace written.")
        return trace_record

    def _write_evidence(self, trace_record):
        try:
            with open("Review Packets/phase_iv_evidence.json", "r") as f:
                data = json.load(f)
        except Exception:
            data = []
            
        data.append(trace_record)
        with open("Review Packets/phase_iv_evidence.json", "w") as f:
            json.dump(data, f, indent=2)

from contracts.execution import TantraExecutionContract
from engine.bhiv_gen.generator import BhivGenerator
from engine.external.generator import ExternalGenerator
import logging

logger = logging.getLogger(__name__)

class EngineRouter:
    def __init__(self):
        self.indigenous_engine = BhivGenerator()
        self.external_engine = ExternalGenerator()

    def route(self, contract: TantraExecutionContract):
        logger.info(f"Routing execution {contract.execution_id}")
        
        # Deterministic routing logic
        if contract.engine_preference == "indigenous":
            return self.indigenous_engine.generate(contract)
        elif contract.engine_preference == "external":
            return self.external_engine.generate(contract)
        else:
            # Default to indigenous for sovereignty proof
            return self.indigenous_engine.generate(contract)

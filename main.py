from execution.ttv_executor import TtvExecutor
import os

def main():
    print("--- Starting TANTRA Convergence Proof ---")
    
    # Ensure folders exist
    os.makedirs("Review Packets", exist_ok=True)
    
    executor = TtvExecutor()
    
    print("\n--- Phase 5: Executing Hybrid Workflow (Indigenous Engine) ---")
    # Simulate UNIGURU call
    result_indigenous = executor.execute(
        prompt="A sweeping cinematic shot of a futuristic smart-farm at dawn",
        engine_preference="indigenous"
    )
    
    print("\n--- Phase 5: Executing Hybrid Workflow (External Engine) ---")
    # Simulate Gurukul call
    result_external = executor.execute(
        prompt="Time-lapse of crop growth with dynamic weather patterns",
        engine_preference="external"
    )
    
    print("\n--- Convergence Proof Complete ---")
    print("Runtime evidence generated in 'Review Packets/phase_iv_evidence.json'")

if __name__ == "__main__":
    main()

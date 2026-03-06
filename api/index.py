from fastapi import FastAPI
import random
from datetime import datetime

app = FastAPI()

# Simulated database of LED Batch runs
@app.get("/api/metrics")
def get_metrics():
    # Simulate data Mojo would care about: 
    # Brightness (Nits), Quantum Yield (%), and Power (mW)
    data = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "batch_id": f"QD-BATCH-{random.randint(100, 999)}",
        "wafer_size": "300mm",
        "emitter_type": "GaN-on-Silicon",
        "metrics": {
            "brightness_nits": round(random.uniform(8000, 12000), 2),
            "quantum_yield": round(random.uniform(0.88, 0.96), 3),
            "power_efficiency_mw": round(random.uniform(1.2, 2.5), 2)
        },
        "status": "PASS" if random.random() > 0.1 else "REVISE"
    }
    return data
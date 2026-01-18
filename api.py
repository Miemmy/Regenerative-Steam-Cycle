from fastapi import FastAPI
from pydantic import BaseModel
from solver import RegenerativeCycle
import uvicorn

app = FastAPI(title="Thermo Cycle API", description="Backend for Rankine Cycle Calc")

# Define the Input Schema (Data Validation)
class CycleInput(BaseModel):
    P_boiler: float
    T_superheat: float
    P_cond: float

@app.get("/")
def home():
    return {"message": "Thermo API is running. POST to /calculate"}

@app.post("/calculate")
def calculate_cycle(data: CycleInput):
    # 1. Initialize the Physics Engine with data from the request
    cycle = RegenerativeCycle(
        P_boiler_bar=data.P_boiler,
        T_boiler_C=data.T_superheat,
        P_cond_bar=data.P_cond
    )
    
    # 2. Run Calculation
    results = cycle.solve()
    
    # 3. Return JSON
    return results

# This allows running the file directly for debugging
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
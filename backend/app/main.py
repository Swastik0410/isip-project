from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import Optional
import uvicorn
import uuid

app = FastAPI(title="ISIP Backend")

# In-memory stores (replace with DB in prod)
advisors = {}
apps = {}
alerts = {}

class AdvisorVerifyRequest(BaseModel):
    name: str
    registration_no: Optional[str] = None

class VerificationResult(BaseModel):
    status: str
    score: int
    evidence: list

@app.post("/verify/advisor", response_model=VerificationResult)
def verify_advisor(req: AdvisorVerifyRequest):
    # Simple fuzzy match placeholder
    name = req.name.strip().lower()
    if req.registration_no and req.registration_no.startswith("SEBI-"):
        return {"status": "verified", "score": 95, "evidence": ["Exact match in SEBI registry (mock)"]}
    if "invest" in name or "pro" in name:
        return {"status": "suspicious", "score": 30, "evidence": ["Promotional keywords in name"]}
    return {"status": "unverified", "score": 50, "evidence": ["No exact match found (mock)"]}

@app.post("/verify/app")
def verify_app(package_name: str):
    # placeholder logic
    if "scam" in package_name:
        return {"status": "malicious", "score": 10, "evidence": ["Known scam package"]}
    return {"status": "unknown", "score": 60, "evidence": ["No matching records in mock DB"]}

@app.post("/submit/evidence")
async def submit_evidence(file: UploadFile = File(...)):
    content = await file.read()
    sid = str(uuid.uuid4())
    # Store minimal metadata
    alerts[sid] = {"filename": file.filename, "size": len(content)}
    return {"submission_id": sid, "status": "received"}

@app.get("/alerts")
def list_alerts():
    return alerts

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)

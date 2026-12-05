from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from agents.orchestrator import run_demo_briefing
from agents.analysts import financial_educator,market_analyst,macro_analyst
from agents.fraud_sentinel import scan_claim
from risk.engine import assess_paper_trade
app=FastAPI(title="MtaaSignal API",version="0.1.0",description="Offline-first educational demo.")
class Claim(BaseModel):question:str=Field(min_length=3,max_length=2000)
class RiskInput(BaseModel):
    portfolio_value:float=Field(gt=0);position_value:float=Field(gt=0);current_drawdown_pct:float=Field(ge=0,le=100);existing_exposure_pct:float=Field(ge=0,le=100)
@app.get("/health")
def health():return {"status":"ok","mode":"demo","version":"0.1.0"}
@app.get("/api/v1/briefing")
def briefing():return run_demo_briefing()
@app.get("/api/v1/education/{topic}")
def education(topic:str):return financial_educator(topic)
@app.post("/api/v1/fraud-scan")
def fraud(payload:Claim):return scan_claim(payload.question)
@app.post("/api/v1/market-analysis")
def market(prices:list[float]):return market_analyst(prices)
@app.post("/api/v1/macro-analysis")
def macro(payload:dict):
    try:return macro_analyst(str(payload["indicator"]),[float(x) for x in payload["values"]])
    except (KeyError,TypeError,ValueError) as e:raise HTTPException(422,"Provide indicator and numeric values.") from e
@app.post("/api/v1/paper-risk-check")
def risk(payload:RiskInput):
    try:return assess_paper_trade(payload.portfolio_value,payload.position_value,payload.current_drawdown_pct,payload.existing_exposure_pct)
    except ValueError as e:raise HTTPException(422,str(e)) from e

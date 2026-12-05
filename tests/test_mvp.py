from fastapi.testclient import TestClient
from api.main import app
from agents.analysts import macro_analyst,market_analyst
from agents.fraud_sentinel import scan_claim
from risk.engine import assess_paper_trade
client=TestClient(app)
def test_health():assert client.get("/health").json()["status"]=="ok"
def test_demo_label():assert "FICTIONAL" in client.get("/api/v1/briefing").json()["data_label"]
def test_macro():assert macro_analyst("x",[100,110])["change_pct"]==10
def test_market():assert market_analyst([100,110])["period_return_pct"]==10
def test_invalid_market():assert market_analyst([100])["status"]=="insufficient_or_invalid_data"
def test_fraud():assert scan_claim("Guaranteed 100% profit")["risk_level"]=="review"
def test_risk_limit():assert not assess_paper_trade(10000,1500,2,20)["allowed"]
def test_api_fraud():assert client.post("/api/v1/fraud-scan",json={"question":"Guaranteed returns"}).status_code==200

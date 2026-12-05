from agents.analysts import macro_analyst,commodity_analyst,market_analyst,financial_educator
from agents.fraud_sentinel import scan_claim
def run_demo_briefing()->dict:
    return {"mode":"offline_demo","data_label":"FICTIONAL DEMONSTRATION DATA — NOT LIVE MARKET DATA","agents":[macro_analyst("Demo inflation index",[100,101.2,102.5,103.1]),commodity_analyst([{"commodity":"Maize (demo)","start_price":100,"end_price":108},{"commodity":"Rice (demo)","start_price":100,"end_price":104},{"commodity":"Fuel (demo)","start_price":100,"end_price":97}]),market_analyst([100,101,99,103,104]),financial_educator("inflation"),scan_claim("Guaranteed 100% profit. Act now and pay a fee to unlock withdrawals.")]}

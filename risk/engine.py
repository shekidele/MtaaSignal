from core.config import settings
def assess_paper_trade(portfolio_value:float,position_value:float,current_drawdown_pct:float,existing_exposure_pct:float)->dict:
    if portfolio_value<=0 or position_value<=0:raise ValueError("Portfolio and position values must be positive.")
    pct=position_value/portfolio_value*100; total=existing_exposure_pct+pct
    checks={"position_limit":pct<=settings.max_position_pct,"portfolio_exposure_limit":total<=settings.max_portfolio_exposure_pct,"drawdown_limit":current_drawdown_pct<settings.max_drawdown_pct}
    ok=all(checks.values())
    return {"mode":"paper_only","allowed":ok,"checks":checks,"position_pct":round(pct,2),"proposed_exposure_pct":round(total,2),"decision":"SIMULATION_ALLOWED" if ok else "BLOCKED_BY_RISK_RULES","disclaimer":"Educational simulation, not a trade recommendation."}

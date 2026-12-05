from statistics import mean
def macro_analyst(indicator:str,values:list[float])->dict:
    if not values:return {"agent":"Macro Analyst","status":"insufficient_data"}
    delta=values[-1]-values[0]; pct=delta/abs(values[0])*100 if values[0] else None
    return {"agent":"Macro Analyst","indicator":indicator,"latest":values[-1],"change":round(delta,3),"change_pct":round(pct,2) if pct is not None else None,"summary":f"{indicator} moved from {values[0]} to {values[-1]}; this does not establish a cause."}
def commodity_analyst(rows:list[dict])->dict:
    out=[]
    for x in rows:
        a,b=float(x["start_price"]),float(x["end_price"])
        out.append({"commodity":x["commodity"],"change_pct":round((b/a-1)*100,2) if a else None})
    return {"agent":"Commodity Analyst","items":out,"note":"Descriptive changes only; supply shocks require corroborating evidence."}
def market_analyst(prices:list[float])->dict:
    if len(prices)<2 or any(p<=0 for p in prices):return {"agent":"Market Analyst","status":"insufficient_or_invalid_data"}
    rs=[(prices[i]/prices[i-1]-1)*100 for i in range(1,len(prices))]
    return {"agent":"Market Analyst","period_return_pct":round((prices[-1]/prices[0]-1)*100,2),"average_period_return_pct":round(mean(rs),3),"moving_average":round(mean(prices[-min(3,len(prices)):]),3),"note":"Illustrative calculations; no prediction is implied."}
def financial_educator(topic:str)->dict:
    lessons={"inflation":"Inflation is a general rise in prices; the same amount of money buys fewer goods.","diversification":"Diversification spreads exposure. It may reduce concentration risk but cannot remove all risk.","compound_interest":"Compound growth means returns can themselves earn returns. Outcomes vary and losses are possible.","budgeting":"A budget compares money coming in with money going out to clarify spending trade-offs."}
    key=topic.lower().strip()
    return {"agent":"Financial Educator","topic":key,"explanation":lessons.get(key,"Try inflation, diversification, compound_interest or budgeting.")}

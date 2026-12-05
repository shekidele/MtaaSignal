import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import streamlit as st
import pandas as pd
import plotly.express as px
from agents.orchestrator import run_demo_briefing
from agents.analysts import financial_educator
from agents.fraud_sentinel import scan_claim
from risk.engine import assess_paper_trade
st.set_page_config(page_title="MtaaSignal",page_icon="🌍",layout="wide")
st.title("🌍 MtaaSignal");st.caption("Open Economic Intelligence for Everyone")
st.warning("DEMO MODE — built-in observations are fictional, not live data.")
brief=run_demo_briefing()
a,b,c=st.columns(3);a.metric("Demo inflation index","103.1","+3.1 baseline");b.metric("Maize demo change","+8.0%","fictional");c.metric("Market demo return","+4.0%","illustrative")
st.plotly_chart(px.bar(pd.DataFrame({"Commodity":["Maize","Rice","Fuel"],"Change (%)":[8,4,-3]}),x="Commodity",y="Change (%)"),use_container_width=True)
st.subheader("Agent briefing")
for item in brief["agents"]:
    with st.expander(item.get("agent","Agent")):st.json(item)
l,r=st.columns(2)
with l:
    st.subheader("Paper-trade risk sandbox");v=st.number_input("Portfolio value",min_value=1.,value=10000.);p=st.number_input("Position value",min_value=1.,value=500.);e=st.slider("Existing exposure (%)",0.,100.,20.);d=st.slider("Drawdown (%)",0.,100.,2.)
    if st.button("Check risk limits"):st.json(assess_paper_trade(v,p,d,e))
with r:
    st.subheader("Scam-awareness checker");claim=st.text_area("Suspicious claim","Guaranteed 100% profit. Act now and pay a fee to unlock withdrawals.")
    if st.button("Scan wording"):st.json(scan_claim(claim))
    st.caption("Heuristic only; a clean scan does not prove legitimacy.")
topic=st.selectbox("Learn a concept",["inflation","diversification","compound_interest","budgeting"]);st.info(financial_educator(topic)["explanation"])
st.caption("Educational use only. No real trades are placed.")

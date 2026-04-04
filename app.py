import streamlit as st
import pandas as pd
import json, hashlib, hmac, datetime, uuid
from typing import List, Dict, Optional
from pydantic import BaseModel
from langgraph.graph import StateGraph, END

HV_THRESHOLD = 10000
FRAUD_THRESHOLD = 0.65
FAILURE_WARN = 0.15
SECRET = b"bank-secret"

class State(BaseModel):
    transaction_batch: List[Dict] = []
    failure_rate: float = 0
    fraud_candidates: List[Dict] = []
    high_value_txns: List[Dict] = []
    complaints: List[Dict] = []
    category: str = ""
    risk_level: int = 0
    signal_score: float = 0
    department: str = ""
    case_id: str = ""
    human_required: bool = False
    human_decision: Optional[str] = None
    retry_count: int = 0
    audit_log: List[Dict] = []
    status: str = "INIT"
    next_step: str = ""

def audit(state, event):
    prev = state.audit_log[-1]["hash"] if state.audit_log else "GENESIS"
    entry = {"event": event, "time": str(datetime.datetime.utcnow()), "prev": prev}
    h = hmac.new(SECRET, (prev + json.dumps(entry)).encode(), hashlib.sha256).hexdigest()
    entry["hash"] = h[:16]
    state.audit_log.append(entry)
    return state

def detect_node(state):
    tx = state.transaction_batch
    state.failure_rate = len([t for t in tx if t.get("status") == "failed"]) / max(len(tx), 1)
    state.fraud_candidates = [t for t in tx if t.get("fraud_score", 0) > FRAUD_THRESHOLD]
    state.high_value_txns = [t for t in tx if t.get("amount", 0) > HV_THRESHOLD]
    state.complaints = [t for t in tx if t.get("complaint")]
    return audit(state, "detect")

def signal_node(state):
    score = 0
    if state.failure_rate > FAILURE_WARN: score += 20
    if state.fraud_candidates: score += 40
    if state.high_value_txns: score += 25
    if state.complaints: score += 15

    state.signal_score = score
    state.category = "fraud" if state.fraud_candidates else "risk" if state.high_value_txns else "clear"
    state.risk_level = min(score, 100)
    return audit(state, "signal")

def route_node(state):
    state.department = state.category
    state.case_id = str(uuid.uuid4())[:8]
    return audit(state, "route")

def human_node(state):
    if state.risk_level >= 50:
        state.human_required = True
        state.next_step = "wait"
    else:
        state.next_step = "go"
    return state

def action_node(state):
    if state.category == "fraud":
        state.status = "BLOCK"
    elif state.category == "risk":
        state.status = "REVIEW"
    else:
        state.status = "OK"
    return audit(state, "action")

def roi_node(state):
    system_cost = 500
    fraud_saved = sum(t.get("amount", 0) for t in state.fraud_candidates)
    net_gain = fraud_saved - system_cost
    roi = (net_gain / system_cost) * 100 if system_cost else 0
    state.audit_log.append({"event": "roi", "roi": roi})
    state.roi = roi
    return state

def build():
    g = StateGraph(State)
    g.add_node("detect", detect_node)
    g.add_node("signal", signal_node)
    g.add_node("route", route_node)
    g.add_node("human", human_node)
    g.add_node("action", action_node)
    g.add_node("roi", roi_node)

    g.set_entry_point("detect")
    g.add_edge("detect", "signal")
    g.add_edge("signal", "route")
    g.add_edge("route", "human")
    g.add_edge("human", "action")
    g.add_edge("action", "roi")
    g.add_edge("roi", END)

    return g.compile()

st.title("🏦 Bank AI System + ROI Dashboard")

uploaded_file = st.file_uploader("Upload Transaction File", type=["csv", "xlsx"])

if uploaded_file:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.write("### Data Preview", df.head())

    if st.button("Run Analysis"):
        app = build()
        result = app.invoke(State(transaction_batch=df.to_dict(orient="records")))

        st.success("Analysis Complete")

        st.metric("Risk Level", result["risk_level"])
        st.metric("Category", result["category"])
        st.metric("Department", result["department"])
        st.metric("Final Status", result["status"])
        st.metric("ROI (%)", round(result.get("roi", 0), 2))

        st.json(result["audit_log"])

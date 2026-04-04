# 🏦 Bank AI Control — Streamlit Dashboard

A production-ready Streamlit dashboard for the Bank AI System.  
Mirrors the LangGraph pipeline from the original Colab notebook — without requiring LangGraph so it deploys easily on Streamlit Cloud.

---

## Features

| Page | Description |
|------|-------------|
| 📊 Dashboard | KPI cards, Case Categories bar chart, Risk Status donut, signal breakdown |
| 💳 Transactions | Filterable table with fraud-score highlighting, summary stats, CSV export |
| 📁 Cases | Fraud candidates, high-value txns, complaints, manual approve/reject override |
| 🔍 Audit Log | HMAC chain viewer, JSON export, full pipeline state download |
| ⬆️ Upload & Run | Upload CSV/Excel or use built-in sample data, runs full pipeline |

---

## Quick Start

```bash
# 1. Clone / unzip
cd bank_ai_system

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run
streamlit run app.py
```

Open http://localhost:8501 in your browser.

---

## Deploy to Streamlit Cloud

1. Push this folder to a GitHub repository.
2. Go to https://share.streamlit.io → **New app**.
3. Select your repo, branch `main`, and set **Main file path** to `app.py`.
4. Click **Deploy** — done.

---

## File Structure

```
bank_ai_system/
├── app.py                    # Entry point & sidebar navigation
├── requirements.txt
├── .streamlit/
│   └── config.toml           # Theme & server config
├── utils/
│   ├── engine.py             # AI pipeline (detect → signal → route → human → action)
│   └── helpers.py            # File loading, badge helpers
├── pages/
│   ├── dashboard.py
│   ├── transactions.py
│   ├── cases.py
│   ├── audit.py
│   └── upload.py
└── sample_data/
    └── sample_transactions.csv
```

---

## CSV Schema

| Column | Type | Required | Notes |
|--------|------|----------|-------|
| `amount` | numeric | ✅ | Transaction value in USD |
| `status` | string | ✅ | `success` / `failed` / `pending` |
| `fraud_score` | float 0–1 | ✅ | Model confidence score |
| `complaint` | string | ❌ | Complaint text or leave empty |

---

## Pipeline Logic

```
detect → signal → route → human → (retry loop) → action
```

| Node | What it does |
|------|-------------|
| `detect` | Calculates failure rate, fraud candidates, high-value txns, complaints |
| `signal` | Scores signals (fraud +40, high-value +25, failure +20, complaint +15) |
| `route` | Assigns department & generates Case ID |
| `human` | Requires human review if risk ≥ 50 |
| `action` | Sets final status: BLOCKED / REVIEW / OK |

Audit entries are chained with HMAC-SHA256 for tamper-evidence.

---

## License

MIT

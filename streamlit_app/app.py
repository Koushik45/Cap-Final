from __future__ import annotations

import requests
import streamlit as st
import pandas as pd

API_BASE = "http://localhost:8001/api/v1"


def safe_request(method: str, url: str, **kwargs) -> requests.Response | None:
    try:
        return requests.request(method=method, url=url, **kwargs)
    except requests.RequestException as exc:
        st.error("Could not reach the backend API. Start the FastAPI server and try again.")
        with st.expander("Connection details"):
            st.caption(f"{exc}")
        return None


SECTION_META = {
    "Product Q&A": {
        "icon": "Product",
        "subtitle": "Ask anything about products, policy, and usage with grounded sources.",
    },
    "Compare Products": {
        "icon": "Compare",
        "subtitle": "Contrast products by value, features, and fitness for the buyer.",
    },
    "Recommendations": {
        "icon": "Recommend",
        "subtitle": "Cross-sell options with context-aware reasoning.",
    },
    "Customer Insights": {
        "icon": "Insights",
        "subtitle": "Read interaction trends, conversion, and intent signals.",
    },
    "Analytics": {
        "icon": "Analytics",
        "subtitle": "Track popular queries, failures, and feedback signals.",
    },
}


st.set_page_config(page_title="Retail GenAI Assistant", page_icon="🛍", layout="wide")

st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=IBM+Plex+Mono:wght@400;600&display=swap');

      :root {
        --bg-main: #050505;
        --bg-surface: #111111;
        --bg-surface-2: #1b1b1b;
        --text-main: #f4f4f4;
        --text-muted: #b5b5b5;
        --border: #2a2a2a;
        --accent: #71f6ba;
        --accent-2: #2dd4bf;
      }

      html, body, [class*="css"] {
        font-family: 'Space Grotesk', sans-serif;
      }

      .stApp {
        color: var(--text-main);
        background:
          radial-gradient(1200px 500px at 98% -10%, rgba(45, 212, 191, 0.16), rgba(0, 0, 0, 0)),
          radial-gradient(700px 400px at 0% 0%, rgba(113, 246, 186, 0.12), rgba(0, 0, 0, 0)),
          linear-gradient(180deg, #050505 0%, #090909 100%);
      }

      [data-testid="stHeader"] {
        background: transparent;
      }

      [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0e0e0e 0%, #121212 100%);
        border-right: 1px solid var(--border);
      }

      h1, h2, h3, h4, h5, h6, p, label, span {
        color: var(--text-main);
      }

      .hero-wrap {
        margin-bottom: 0.9rem;
        padding: 1.15rem 1.2rem;
        border: 1px solid var(--border);
        border-radius: 14px;
        background: linear-gradient(130deg, rgba(26, 26, 26, 0.95), rgba(12, 12, 12, 0.95));
        box-shadow: 0 0 0 1px rgba(255, 255, 255, 0.03) inset;
        animation: reveal 550ms ease-out 1;
      }

      .hero-title {
        margin: 0;
        font-size: 1.8rem;
        line-height: 1.2;
      }

      .hero-sub {
        margin-top: 0.35rem;
        color: var(--text-muted);
      }

      .section-bar {
        margin: 0.65rem 0 1rem;
        border-left: 3px solid var(--accent);
        padding: 0.45rem 0.7rem;
        background: rgba(255, 255, 255, 0.02);
        border-radius: 8px;
      }

      .soft-card {
        margin: 0.5rem 0;
        padding: 0.7rem 0.85rem;
        border: 1px solid var(--border);
        border-radius: 10px;
        background: linear-gradient(160deg, #111111, #0c0c0c);
      }

      .stTextInput input,
      .stTextArea textarea,
      [data-baseweb="select"] > div,
      [data-baseweb="input"] > div,
      .stNumberInput input {
        background-color: var(--bg-surface-2);
        color: var(--text-main);
        border: 1px solid var(--border);
      }

      .stButton button {
        border-radius: 10px;
        border: 1px solid #3b3b3b;
        color: #f4f4f4;
        background: linear-gradient(140deg, #222222, #141414);
      }

      .stButton button:hover {
        border-color: var(--accent-2);
        transform: translateY(-1px);
      }

      [data-testid="stMetricValue"] {
        font-family: 'IBM Plex Mono', monospace;
      }

      [data-testid="stCodeBlock"], .stJson {
        border: 1px solid var(--border);
      }

      @keyframes reveal {
        from {
          opacity: 0;
          transform: translateY(8px);
        }
        to {
          opacity: 1;
          transform: translateY(0);
        }
      }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-wrap">
      <h1 class="hero-title">Retail / E-Commerce Product Assistant</h1>
      <div class="hero-sub">Interactive product Q&A, comparison, recommendations, and customer intelligence.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption("Built for rapid sales-assist exploration with grounded sources and analytics.")

with st.sidebar:
    st.header("Control Panel")
    api_base = st.text_input("Backend URL", value=API_BASE)
    if st.button("Check Backend", use_container_width=True):
        health = safe_request("get", f"{api_base}/health", timeout=8)
        if health and health.ok:
            st.success("Backend is online")
        elif health:
            st.warning("Backend responded with an error")

    st.markdown("---")
    section = st.selectbox(
        "Sections",
        options=list(SECTION_META.keys()),
    )
    st.caption("Tip: switch sections without losing earlier output on the page rerun.")

st.markdown(
    f"""
    <div class="section-bar">
      <strong>{SECTION_META[section]['icon']} | {section}</strong><br>
      <span style="color: #b5b5b5;">{SECTION_META[section]['subtitle']}</span>
    </div>
    """,
    unsafe_allow_html=True,
)

if section == "Product Q&A":
    if "qa_question" not in st.session_state:
        st.session_state["qa_question"] = ""

    st.markdown('<div class="soft-card"><strong>Quick prompts</strong></div>', unsafe_allow_html=True)
    q1, q2, q3 = st.columns(3)
    if q1.button("Warranty policy", use_container_width=True):
        st.session_state["qa_question"] = "What is your warranty policy for electronics?"
    if q2.button("Best for travel", use_container_width=True):
        st.session_state["qa_question"] = "Which products are best for frequent travelers?"
    if q3.button("Budget choice", use_container_width=True):
        st.session_state["qa_question"] = "What is the best value option under a moderate budget?"

    question = st.text_area(
        "Ask about products, policies, features or usage",
        height=120,
        key="qa_question",
        placeholder="Example: Which headphones offer long battery life and good comfort?",
    )
    top_k = st.slider("Top-K retrieval", min_value=1, max_value=8, value=4)
    if st.button("Ask", key="ask_btn", use_container_width=True):
        if question.strip():
            with st.spinner("Retrieving sources and generating answer..."):
                resp = safe_request("post", f"{api_base}/ask", json={"question": question, "top_k": top_k}, timeout=60)
            if resp and resp.ok:
                data = resp.json()
                st.subheader("Answer")
                st.write(data["answer"])
                st.subheader("Sources")
                for idx, src in enumerate(data["sources"], start=1):
                    with st.expander(f"Source {idx}: {src['title']}", expanded=False):
                        st.write(f"Type: {src['source_type']} | ID: {src['source_id']}")
                        st.caption(src.get("snippet", ""))
            elif resp:
                st.error(resp.text)

elif section == "Compare Products":
    st.write("Enter 2 to 4 product IDs separated by commas, for example: 1001,1002")
    raw_ids = st.text_input("Product IDs", value="1001,1002")
    if st.button("Compare", key="compare_btn", use_container_width=True):
        ids = [x.strip() for x in raw_ids.split(",") if x.strip()]
        with st.spinner("Building comparison summary..."):
            resp = safe_request("post", f"{api_base}/compare", json={"product_ids": ids}, timeout=60)
        if resp and resp.ok:
            data = resp.json()
            products = data.get("compared_products", [])

            k1, k2 = st.columns(2)
            k1.metric("Products compared", len(products))
            avg_rating = 0.0
            if products:
                avg_rating = round(sum(float(p.get("rating", 0)) for p in products) / len(products), 2)
            k2.metric("Average rating", avg_rating)

            st.subheader("Comparison")
            st.write(data["comparison"])
            with st.expander("View compared product details", expanded=False):
                st.dataframe(products, use_container_width=True)
        elif resp:
            st.error(resp.text)

elif section == "Recommendations":
    if "rec_context" not in st.session_state:
        st.session_state["rec_context"] = "I travel a lot"

    product_id = st.text_input("Main Product ID", value="1001")
    c1, c2, c3 = st.columns(3)
    if c1.button("Travel", use_container_width=True):
        st.session_state["rec_context"] = "I travel a lot and need long battery life"
    if c2.button("Remote Work", use_container_width=True):
        st.session_state["rec_context"] = "I work from home and join daily video meetings"
    if c3.button("Budget Buyer", use_container_width=True):
        st.session_state["rec_context"] = "I want strong value for money"

    user_query = st.text_input("User context (optional)", key="rec_context")
    if st.button("Recommend", key="recommend_btn", use_container_width=True):
        with st.spinner("Generating recommendations..."):
            resp = safe_request(
                "post",
                f"{api_base}/recommend",
                json={"product_id": product_id, "user_query": user_query},
                timeout=60,
            )
        if resp and resp.ok:
            data = resp.json()
            st.subheader("Recommendations")
            recs = data.get("recommendations", [])
            if not recs:
                st.info("No recommendations found for this product.")
            for item in recs:
                st.markdown(
                    f"""
                    <div class="soft-card">
                      <strong>{item['name']}</strong> ({item['product_id']})<br>
                      <span style="color:#b5b5b5;">{item['reason']}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            st.subheader("Explanation")
            st.write(data["explanation"])

            helpful = st.radio("Was this recommendation helpful?", options=["Yes", "No"], horizontal=True)
            notes = st.text_input("Feedback notes (optional)")
            if st.button("Submit Feedback", key="feedback_btn", use_container_width=True):
                with st.spinner("Saving feedback..."):
                    fb_resp = safe_request(
                        "post",
                        f"{api_base}/feedback",
                        json={
                            "endpoint": "recommend",
                            "query": user_query,
                            "helpful": helpful == "Yes",
                            "notes": notes,
                        },
                        timeout=30,
                    )
                if fb_resp and fb_resp.ok:
                    st.success("Feedback saved")
                elif fb_resp:
                    st.error(fb_resp.text)
        elif resp:
            st.error(resp.text)

elif section == "Customer Insights":
    category = st.text_input("Category filter (optional)", value="Electronics", placeholder="Electronics")
    pid = st.text_input("Product ID filter (optional)", value="")
    if st.button("Generate Insights", key="insights_btn", use_container_width=True):
        payload = {
            "category": category if category else None,
            "product_id": pid if pid else None,
        }
        with st.spinner("Analyzing interaction signals..."):
            resp = safe_request("post", f"{api_base}/insights", json=payload, timeout=60)
        if resp and resp.ok:
            data = resp.json()
            metrics = data.get("metrics", {})

            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Records", metrics.get("records", 0))
            c2.metric("Avg rating", metrics.get("avg_rating", 0))
            c3.metric("Avg session (mins)", metrics.get("avg_session_mins", 0))
            c4.metric("Conversion %", metrics.get("conversion_rate", 0))

            st.subheader("Summary")
            st.write(data["summary"])

            intents = metrics.get("top_intents", {})
            if intents:
                st.subheader("Top Intents")
                intents_df = pd.DataFrame(
                    [{"Intent": k, "Count": v} for k, v in intents.items()]
                ).set_index("Intent")
                st.bar_chart(intents_df)

            with st.expander("Raw metrics", expanded=False):
                st.json(metrics)
        elif resp:
            st.error(resp.text)

elif section == "Analytics":
    if st.button("Refresh Analytics", key="analytics_btn", use_container_width=True):
        with st.spinner("Loading analytics..."):
            resp = safe_request("get", f"{api_base}/analytics", timeout=30)
        if resp and resp.ok:
            data = resp.json()
            popular_queries = data.get("popular_queries", [])
            failed_searches = data.get("failed_searches", [])
            feedback = data.get("feedback", [])

            a1, a2, a3 = st.columns(3)
            a1.metric("Popular queries", len(popular_queries))
            a2.metric("Failed searches", len(failed_searches))
            a3.metric("Feedback signals", sum(int(x.get("count", 0)) for x in feedback))

            left, right = st.columns(2)
            with left:
                st.subheader("Popular Queries")
                if popular_queries:
                    st.dataframe(popular_queries, use_container_width=True)
                else:
                    st.info("No query logs yet.")
            with right:
                st.subheader("Failed Searches")
                if failed_searches:
                    st.dataframe(failed_searches, use_container_width=True)
                else:
                    st.info("No failures logged.")

            if feedback:
                st.subheader("Feedback Distribution")
                feedback_df = pd.DataFrame(
                    [{"Label": "Helpful" if x.get("helpful") else "Not Helpful", "Count": x.get("count", 0)} for x in feedback]
                ).set_index("Label")
                st.bar_chart(feedback_df)
            else:
                st.info("No feedback submitted yet.")
        elif resp:
            st.error(resp.text)

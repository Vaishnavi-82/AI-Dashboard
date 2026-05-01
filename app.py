import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from backend.llm_query import generate_sql

# page config
st.set_page_config(page_title="AI Dashboard", layout="wide")

# DB connect
conn = sqlite3.connect("data.db")

# UI
st.title("📊 AI Data Dashboard")
st.markdown("Ask questions in natural language and get insights instantly.")

query = st.text_input("💬 Enter your question")

# chart selection function
def choose_chart(df):
    cols = df.columns

    # detect time-series
    if any("date" in col.lower() or "time" in col.lower() for col in cols):
        return "line"

    # 2 columns → pie
    if len(cols) == 2:
        return "pie"

    return "bar"

if not query:
    st.info("👆 Enter a question to start analysis")

if query:

    with st.spinner("⏳ Generating insights..."):

        sql = generate_sql(query)
        result = pd.read_sql(sql, conn)

    st.success("✅ Dashboard ready!")

    # layout
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🧠 Generated SQL")
        st.code(sql)

    with col2:
        st.subheader("📋 Result")
        st.dataframe(result)

    # chart section
    if len(result.columns) >= 2:

        st.subheader("📊 Visualization")

        chart_type = choose_chart(result)

        if chart_type == "bar":
            fig = px.bar(result, x=result.columns[0], y=result.columns[1])
            st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "line":
            fig = px.line(result, x=result.columns[0], y=result.columns[1])
            st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "pie":
            fig = px.pie(result, names=result.columns[0], values=result.columns[1])
            st.plotly_chart(fig, use_container_width=True)
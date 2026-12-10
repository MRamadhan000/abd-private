import datetime
import os
import streamlit as st

st.set_page_config(page_title="Test Deployment - LA 311", layout="centered")

st.title("Server Streamlit Aktif")
st.write("Status: **Online** — siap menerima request dari Render & GitHub Actions.")
st.write(f"Waktu server (UTC): `{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S')}`")
st.write(f"Port berjalan: `{os.environ.get('PORT', '8501')}`")